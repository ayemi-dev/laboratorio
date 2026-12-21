"""Escena X4: ESP32, tira flexible de 30 LED y cinco cámaras de cine.

Ejemplo: blender -b -P escena.py -- --toma a --desde 0 --hasta 0
Los colores proceden exclusivamente de la ejecución externa de main.py.
"""
import argparse
import json
import math
import sys
import time
from pathlib import Path

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector


DIR = Path(__file__).resolve().parent
VIDEO = DIR.parent


def opciones():
    p = argparse.ArgumentParser()
    p.add_argument('--toma', choices=list('abcde') + ['pruebas', 'auto'], default='auto')
    p.add_argument('--desde', type=int, default=0)
    p.add_argument('--hasta', type=int)
    p.add_argument('--ancho', type=int, default=540)
    p.add_argument('--alto', type=int, default=960)
    p.add_argument('--fps', type=int, default=15)
    p.add_argument('--muestras', type=int, default=2)
    p.add_argument('--sin-desenfoque', action='store_true', default=True)
    p.add_argument('--reflejos-pantalla', action='store_true',
                   help='En Eevee moderno, activa el módulo de trazado solo en modo SCREEN.')
    p.add_argument('--colores', type=Path)
    p.add_argument('--linea', type=Path, default=VIDEO / 'escenas' / 'linea_tiempo.json')
    p.add_argument('--salida', type=Path, default=VIDEO / 'render')
    return p.parse_args(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else [])


def lineal(v):
    v /= 255
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4


def rgb(hexadecimal):
    return tuple(lineal(int(hexadecimal[i:i+2], 16)) for i in (0, 2, 4))


def material(nombre, color, rugosidad=0.35, metal=0, emision=0):
    m = bpy.data.materials.new(nombre)
    m.use_nodes = True
    b = m.node_tree.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value = (*color, 1)
    b.inputs['Roughness'].default_value = rugosidad
    b.inputs['Metallic'].default_value = metal
    b.inputs['Emission Color'].default_value = (*color, 1)
    b.inputs['Emission Strength'].default_value = emision
    return m


def caja(nombre, posicion, dimensiones, mat, bisel=0.0002, angulo=0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=posicion)
    obj = bpy.context.object
    obj.name = nombre
    obj.dimensions = dimensiones
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.rotation_euler.z = angulo
    obj.data.materials.append(mat)
    if bisel:
        mod = obj.modifiers.new('Bordes mecanizados', 'BEVEL')
        mod.width = bisel
        mod.segments = 2
        obj.modifiers.new('Normales', 'WEIGHTED_NORMAL')
    return obj


def cable(nombre, puntos, mat, radio=0.0006):
    curva = bpy.data.curves.new(nombre, 'CURVE')
    curva.dimensions = '3D'
    curva.resolution_u = 18
    curva.bevel_depth = radio
    curva.bevel_resolution = 3
    spline = curva.splines.new('BEZIER')
    spline.bezier_points.add(len(puntos) - 1)
    for p, co in zip(spline.bezier_points, puntos):
        p.co = co
        p.handle_left_type = p.handle_right_type = 'AUTO'
    obj = bpy.data.objects.new(nombre, curva)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(mat)
    return obj


def luz(nombre, pos, color, potencia, radio, tipo='POINT'):
    dato = bpy.data.lights.new(nombre, tipo)
    dato.color = color
    dato.energy = potencia
    if tipo == 'POINT':
        dato.shadow_soft_size = radio
    else:
        dato.shape = 'DISK'
        dato.size = radio
    obj = bpy.data.objects.new(nombre, dato)
    bpy.context.collection.objects.link(obj)
    obj.location = pos
    return obj


def mirar(obj, objetivo):
    obj.rotation_euler = (Vector(objetivo) - obj.location).to_track_quat('-Z', 'Y').to_euler()


def trayectoria():
    # Muestreo por longitud de arco: 500 mm efectivos, centros de LED cada 16.67 mm.
    muestras = [Vector((0.072 * math.sin(2 * math.pi * j / 1000), 0.40 * (1 - j / 1000), 0.001)) for j in range(1001)]
    distancias = [0.0]
    for a, b in zip(muestras, muestras[1:]):
        distancias.append(distancias[-1] + (b-a).length)
    escala = 0.5 / distancias[-1]
    muestras = [p * escala for p in muestras]
    distancias = [d * escala for d in distancias]

    def posicion(d):
        import bisect
        j = min(1000, max(1, bisect.bisect_left(distancias, d)))
        fraccion = (d - distancias[j-1]) / (distancias[j] - distancias[j-1])
        return muestras[j-1].lerp(muestras[j], fraccion)

    return posicion


def crear_tira(posicion, pcb, blanco, cobre):
    vertices, caras = [], []
    for j in range(151):
        d = 0.5 * j / 150
        p = posicion(d)
        tangente = (posicion(min(0.5, d + .0005)) - posicion(max(0, d - .0005))).normalized()
        normal = Vector((-tangente.y, tangente.x, 0)) * .005
        vertices.extend([tuple(p-normal), tuple(p+normal)])
        if j:
            k = j * 2
            caras.append((k-2, k-1, k+1, k))
    malla = bpy.data.meshes.new('PCB flexible')
    malla.from_pydata(vertices, [], caras)
    obj = bpy.data.objects.new('Tira de 0.5 m', malla)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(pcb)
    solid = obj.modifiers.new('Espesor del flexible', 'SOLIDIFY')
    solid.thickness = .00035
    centros, emisores, luces = [], [], []
    for i in range(30):
        d = (i + .5) / 60
        p = posicion(d)
        t = posicion(d + .001) - posicion(d - .001)
        a = math.atan2(t.y, t.x)
        caja(f'Encapsulado {i:02}', (*p.xy, .0021), (.005, .005, .0017), blanco, .00023, a)
        mat = material(f'Emision LED {i:02}', (0, 0, 0), .22, emision=3.1)
        centro = Vector((p.x, p.y, .00305))
        caja(f'Ventana LED {i:02}', centro, (.00365, .00365, .0005), mat, .00015, a)
        centros.append(centro)
        emisores.append(mat.node_tree.nodes.get('Principled BSDF'))
        luz_led = luz(f'Luz LED {i:02}', (p.x, p.y, .0043), (0, 0, 0), .011, .0023).data
        luz_led.use_shadow = False
        luces.append(luz_led)
        for lado in (-1, 1):
            q = p + Vector((-t.y, t.x, 0)).normalized() * (.0039 * lado)
            caja(f'Pad {i:02} {lado}', (q.x, q.y, .0012), (.0015, .0018, .00015), cobre, .00006, a)
    return centros, emisores, luces


def crear_placa(pcb, metal, cobre, plastico, rojo):
    x, y = -.105, .335
    caja('ESP32 PCB', (x, y, .003), (.028, .055, .0016), pcb, .0008)
    caja('Módulo', (x, y+.009, .005), (.018, .0255, .0022), pcb, .0003)
    caja('Blindaje liso', (x, y+.006, .0072), (.0175, .018, .003), metal, .0006)
    puntos = [(x-.007 + j*.00175, y+.018+(.0023 if j%2 else 0), .00625) for j in range(9)]
    cable('Pista antena', puntos, cobre, .00024)
    for lado in [-1, 1]:
        xx = x + lado*.0115
        caja('Carril de conectores', (xx, y, .0055), (.0024, .0483, .0032), plastico, .00015)
        for j in range(19):
            yy = y + (j-9)*.00254
            caja('Pin', (xx, yy, .009), (.00065, .00065, .006), cobre, .00006)
            caja('Soldadura', (xx, yy, .004), (.0016, .0016, .0003), metal, .0001)
    caja('Conector USB', (x, y-.025, .006), (.008, .007, .004), metal, .0005)
    caja('Interior USB', (x, y-.0286, .006), (.0062, .0005, .0022), plastico, .0001)
    for xx in [x-.0065, x+.0065]:
        caja('Pulsador', (xx, y-.019, .005), (.004, .003, .0028), metal, .00025)
        caja('Botón', (xx, y-.019, .0069), (.002, .002, .001), plastico, .0003)
    caja('Led de encendido', (x+.005, y-.013, .0045), (.0015, .002, .001), rojo, .0001)
    for j in range(9):
        caja('Componente SMD', (x-.007+(j%3)*.006, y-.011+(j//3)*.003, .0044), (.0014,.001,.001), metal if j%3==0 else plastico, .00008)
    return Vector((x+.0115, y-.00508, .012)), Vector((x-.0115, y+.0127, .012)), Vector((x+.0115, y-.0127, .012))


def camara(nombre, objetivo, focal, fstop):
    dato = bpy.data.cameras.new(nombre)
    dato.lens = focal
    dato.sensor_fit = 'HORIZONTAL'
    dato.clip_start = .001
    dato.clip_end = 20
    dato.dof.use_dof = True
    dato.dof.aperture_fstop = fstop
    objeto = bpy.data.objects.new(nombre, dato)
    bpy.context.collection.objects.link(objeto)
    objeto.location = (0, -.1, .03)
    mirar(objeto, objetivo)
    return objeto


def construir(args):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    escena = bpy.context.scene
    escena.render.engine = 'BLENDER_EEVEE'
    escena.render.resolution_x, escena.render.resolution_y = args.ancho, args.alto
    escena.render.resolution_percentage = 100
    escena.render.fps = args.fps
    escena.eevee.taa_render_samples = args.muestras
    # En Eevee 5.3 el modo SCREEN y las sondas planas dependen de este módulo.
    # La configuración ligera permite medir con el módulo desactivado.
    escena.eevee.ray_tracing_method = 'SCREEN'
    escena.eevee.use_raytracing = args.reflejos_pantalla
    escena.render.use_persistent_data = True
    escena.eevee.use_shadows = False
    escena.render.use_motion_blur = False
    escena.render.motion_blur_shutter = .22
    escena.view_settings.view_transform = 'AgX'
    escena.world = bpy.data.worlds.new('Noche')
    escena.world.use_nodes = True
    escena.world.node_tree.nodes['Background'].inputs[0].default_value = (*rgb('0A0D10'), 1)
    escena.world.node_tree.nodes['Background'].inputs[1].default_value = .25
    escritorio = material('Laminado grafito', rgb('0E1217'), .175)
    nodos = escritorio.node_tree.nodes
    links = escritorio.node_tree.links
    ruido = nodos.new('ShaderNodeTexNoise')
    ruido.inputs['Scale'].default_value = 120
    rango = nodos.new('ShaderNodeMapRange')
    rango.inputs['To Min'].default_value = .15
    rango.inputs['To Max'].default_value = .20
    links.new(ruido.outputs['Fac'], rango.inputs['Value'])
    links.new(rango.outputs['Result'], nodos['Principled BSDF'].inputs['Roughness'])
    caja('Escritorio', (0,.15,-.009), (2,2,.018), escritorio, .001)
    sonda = bpy.data.lightprobes.new('Reflejo plano del laminado', 'PLANE')
    sonda.influence_distance = .05
    sonda.clip_start = .001
    plano = bpy.data.objects.new(sonda.name, sonda)
    bpy.context.collection.objects.link(plano)
    plano.location = (0, .15, .001)
    plano.scale = (1, 1, 1)
    pcb = material('PCB negro', rgb('17191C'), .48)
    blanco = material('Cerámica LED', rgb('D2D4D6'), .31)
    cobre = material('Contactos dorados', rgb('B28A3D'), .26, .85)
    metal = material('Aluminio cepillado', rgb('9DA7B0'), .28, .82)
    plastico = material('Plástico negro', rgb('17191C'), .43)
    rojo = material('Indicador fijo', rgb('E52532'), .25, emision=1.1)
    posicion = trayectoria()
    centros, emisores, luces = crear_tira(posicion, pcb, blanco, cobre)
    pin, vdd, tierra = crear_placa(pcb, metal, cobre, plastico, rojo)
    comienzo = posicion(0)
    verde = material('Aislamiento verde', rgb('16A34A'), .35)
    cable_datos = [pin, Vector((-.079, .326, .017)), Vector((-.045, .360, .004)), comienzo + Vector((-.002, .001, .0015))]
    cable('Datos GPIO2', cable_datos, verde)
    cable('Alimentación', [vdd, (-.086,.360,.012),(-.045,.390,.004), comienzo+Vector((.002,.002,.0015))], material('Aislamiento rojo', rgb('A92625')))
    cable('Tierra', [tierra, (-.072,.295,.008),(-.027,.345,.003), comienzo+Vector((.004,0,.0015))], plastico)
    pulso = caja('Destello móvil GPIO2', pin, (.002,.002,.002), material('Pulso verde', rgb('16A34A'), emision=4), .0008)
    pulso.hide_render = True
    contra = luz('Contraluz azul', (-.25,.38,.23), rgb('2F6FEB'), 22, .25, 'AREA')
    mirar(contra,(-.08,.32,0))
    rebote = luz('Recorte tenue', (.18,.12,.25), rgb('D4E2FF'), 8, .18, 'AREA')
    mirar(rebote,(-.08,.32,0))
    camaras = {letra: camara(letra.upper(), centros[8], focal, f) for letra, focal, f in [('a',50,4),('b',100,1.8),('c',70,2.8),('d',40,4),('e',50,2.8)]}
    escena.use_nodes = True
    nodos = escena.node_tree.nodes if hasattr(escena, 'node_tree') else None
    if nodos is not None:
        compositor = escena.node_tree
        entrada = nodos.get('Render Layers') or nodos.new('CompositorNodeRLayers')
        salida = nodos.get('Composite') or nodos.new('CompositorNodeComposite')
        glare = nodos.new('CompositorNodeGlare')
        glare.glare_type = 'FOG_GLOW'
        compositor.links.new(entrada.outputs['Image'], glare.inputs['Image'])
        compositor.links.new(glare.outputs['Image'], salida.inputs['Image'])
    return escena, centros, emisores, luces, pin, cable_datos, pulso, camaras


def animar(escena, camaras, centros, pin, pulso, cable_datos, emisores, luces, datos, tiempo, toma, total, inicio_write, inicio_bucle):
    k = round(tiempo * datos['fps'])
    for color, b, l in zip(datos['cuadros'][k % len(datos['cuadros'])], emisores, luces):
        c = tuple(lineal(v) for v in color)
        b.inputs['Base Color'].default_value = (*c,1)
        b.inputs['Emission Color'].default_value = (*c,1)
        l.color = c
    t = tiempo - total if tiempo >= inicio_bucle else tiempo
    c = camaras[toma]
    if toma == 'a':
        c.location = (.022 + .002*t, -.09 + .006*t, .045)
        objetivo = Vector((-.012,.23,-.015))
        foco = centros[8].lerp(centros[23], min(1,max(0,(t-1.5)/.4)))
    elif toma == 'b':
        indice = 8 + int(tiempo*2) % 14
        objetivo = centros[indice]
        c.location = objetivo + Vector((.035,-.052,.037))
        foco = objetivo
    elif toma == 'c':
        objetivo = Vector((-.070,.335,.004))
        a = .10*math.sin(tiempo*.35)
        c.location = objetivo + Vector((.075 + a*.05,-.13,.135))
        foco = pin
    elif toma == 'd':
        objetivo = Vector((-.025,.19,0))
        c.location = objetivo + Vector((.03*math.sin(tiempo*.3),0,.53))
        foco = objetivo
    else:
        f = min(1,max(0,(tiempo-21)/3))
        objetivo = Vector((-.03,.20,.003))
        c.location = Vector((.025,-.12+.03*f,.11+.16*f))
        foco = objetivo
    mirar(c, objetivo)
    # La distancia del plano focal se mide sobre el eje óptico.
    eje = c.rotation_euler.to_quaternion() @ Vector((0, 0, -1))
    c.data.dof.focus_distance = (Vector(foco) - c.location).dot(eje)
    escena.camera = c
    f = (tiempo - inicio_write)/.5
    pulso.hide_render = not 0 <= f <= 1
    if not pulso.hide_render:
        x = f*(len(cable_datos)-1)
        i = min(len(cable_datos)-2, int(x))
        pulso.location = cable_datos[i].lerp(cable_datos[i+1],x-i)
    bpy.context.view_layer.update()


def main():
    a = opciones()
    linea = json.loads(a.linea.read_text(encoding='utf-8'))
    archivo = a.colores or (VIDEO / 'fuente' / 'colores-30.json')
    datos = json.loads(archivo.read_text(encoding='utf-8'))
    total = linea['duracion']
    if a.hasta is None:
        a.hasta = round(total * a.fps) - 1
    write = next(s['inicio'] for s in linea['escenas'] if s['id']=='write')
    bucle = next(s['inicio'] for s in linea['escenas'] if s['id']=='bucle')
    escenario = construir(a)
    escena, centros, emisores, luces, pin, cable_datos, pulso, camaras = escenario
    a.salida.mkdir(exist_ok=True, parents=True)
    print('MOTOR', escena.render.engine, flush=True)
    print('TRAZADO', escena.eevee.use_raytracing, escena.eevee.ray_tracing_method,
          'PERSISTENTE', escena.render.use_persistent_data, flush=True)
    if a.toma == 'pruebas':
        # Dos fotogramas consecutivos por toma, siempre en la misma sesión.
        # El segundo (índice local 1) es la prueba en caliente.
        tramos = []
        for letra in 'abcde':
            cambio = next(c for c in linea['cambios'] if c['toma'] == letra)
            primero = math.ceil(cambio['inicio'] * a.fps)
            tramos.extend((letra, primero + local) for local in (0, 1))
    else:
        tramos = [(a.toma if a.toma != 'auto' else next(c['toma'] for c in linea['cambios'] if c['inicio'] <= i/a.fps < c['fin']),i) for i in range(a.desde,a.hasta+1)]
    # D y E son planos casi estaticos: un fotograma por toma, con zoom en montaje.
    if a.toma == 'auto':
        fijos = set()
        seleccion = []
        for toma, i in tramos:
            if toma in ('d', 'e'):
                if toma in fijos:
                    continue
                fijos.add(toma)
            seleccion.append((toma, i))
        tramos = seleccion
    proyecciones = {}
    fichero = a.salida / 'proyecciones.json'
    if fichero.exists():
        proyecciones = json.loads(fichero.read_text(encoding='utf-8'))
    for toma, i in tramos:
        cuadro = a.salida / toma / f'cuadro_{i:04}.png'
        if cuadro.is_file() and f'{toma}/{i}' in proyecciones:
            print('EXISTE', toma, i, flush=True)
            continue
        escena.frame_set(i)
        animar(escena,camaras,centros,pin,pulso,cable_datos,emisores,luces,datos,i/a.fps,toma,total,write,bucle)
        carpeta = a.salida / toma
        carpeta.mkdir(exist_ok=True)
        escena.render.image_settings.file_format = 'PNG'
        escena.render.filepath = str(carpeta / f'cuadro_{i:04}.png')
        if (toma, i) == tramos[0]:
            bpy.context.preferences.filepaths.save_version = 0
            bpy.ops.wm.save_as_mainfile(filepath=str(DIR/'escena.blend'))
        t = time.perf_counter()
        bpy.ops.render.render(write_still=True)
        print('TIEMPO', toma, i, round(time.perf_counter()-t, 3), flush=True)
        import gpu
        print('GPU', gpu.platform.renderer_get(), flush=True)
        puntos = [world_to_camera_view(escena,escena.camera,p) for p in centros+[pin]]
        proyecciones[f'{toma}/{i}'] = [[round(p.x*1080,2), round((1-p.y)*1920,2), p.z] for p in puntos]
        fichero.write_text(json.dumps(proyecciones),encoding='utf-8')


if __name__ == '__main__':
    main()
