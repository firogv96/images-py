import os
import shutil
from PIL import Image, ImageDraw
import piexif

BASE_DIR = os.path.join(os.path.expanduser("~"), "Documents", "Prueba Images py")


def generate_exif_with_date(date_str):
    """
    Generates EXIF data bytes with a specific date.
    date_str format: "YYYY:MM:DD HH:MM:SS"
    """
    exif_dict = {"0th": {}, "Exif": {}, "GPS": {}, "1st": {}, "thumbnail": None}
    exif_dict["Exif"][piexif.ExifIFD.DateTimeOriginal] = date_str.encode("utf-8")
    return piexif.dump(exif_dict)


def create_image(path, size=(800, 600), color="blue", text=None, exif_bytes=None):
    """
    Creates a dummy image file.
    """
    img = Image.new("RGB", size, color=color)

    if text:
        draw = ImageDraw.Draw(img)
        # Dibujar un texto simple en la imagen para poder identificarlas visualmente
        # Usaremos coordenadas relativas
        draw.text((size[0] // 4, size[1] // 2), text, fill="white")

    ext = os.path.splitext(path)[1].lower()

    # kwargs para save
    save_kwargs = {}
    if exif_bytes:
        save_kwargs["exif"] = exif_bytes

    try:
        if ext == ".heic":
            # Guardamos como JPEG pero con extensión .heic
            # Pillow usará los bytes 'mágicos' al abrir y funcionará con nuestro código
            img.save(path, format="JPEG", **save_kwargs)
        else:
            img.save(path, **save_kwargs)
    except Exception as e:
        print(f"Error creando {path}: {e}")


def setup_test_environment():
    print("======================================================")
    print(" Restaurando entorno de pruebas en:")
    print(f" {BASE_DIR}")
    print("======================================================\n")

    if os.path.exists(BASE_DIR):
        print("[*] Eliminando carpeta de pruebas existente...")
        try:
            shutil.rmtree(BASE_DIR)
        except Exception as e:
            print(f"[!] Error al eliminar {BASE_DIR}: {e}")
            print(
                "Asegúrate de no tener exploradores de archivos o visores de imágenes abiertos en esa carpeta."
            )
            return

    try:
        os.makedirs(BASE_DIR)
    except Exception as e:
        print(f"[!] Error creando carpeta base: {e}")
        return

    # -----------------------------------------------------
    # 1. PRUEBAS DE CONVERSIÓN (HEIC a JPG)
    # -----------------------------------------------------
    print("[*] Generando archivos para validación de conversión...")
    conv_dir = os.path.join(BASE_DIR, "1_Conversion_HEIC")
    os.makedirs(conv_dir)

    # HEIC sin EXIF
    create_image(
        os.path.join(conv_dir, "foto_sin_exif.heic"), color="red", text="HEIC Sin EXIF"
    )

    # HEIC con EXIF (fecha específica para ver si el renombrado extrae bien la fecha)
    exif_data1 = generate_exif_with_date("2023:05:15 10:30:00")
    create_image(
        os.path.join(conv_dir, "foto_con_exif.heic"),
        color="green",
        text="HEIC Con EXIF (15/05/2023)",
        exif_bytes=exif_data1,
    )

    # HEIC en subcarpeta para probar el switch de subcarpetas
    conv_subdir = os.path.join(conv_dir, "Subcarpeta_Viaje")
    os.makedirs(conv_subdir)
    create_image(
        os.path.join(conv_subdir, "foto_viaje.heic"),
        color="purple",
        text="HEIC en Subcarpeta",
    )

    # HEIC ya nombrados correctamente con todos los prefijos conocidos
    create_image(
        os.path.join(conv_dir, "2023_05_15_ya_nombrado.heic"),
        color="cyan",
        text="Ya nombrado (_)",
    )
    create_image(
        os.path.join(conv_dir, "2023-05-15_ya_nombrado.heic"),
        color="cyan",
        text="Ya nombrado (-)",
    )
    create_image(
        os.path.join(conv_dir, "2023.05.15_ya_nombrado.heic"),
        color="cyan",
        text="Ya nombrado (.)",
    )
    create_image(
        os.path.join(conv_dir, "20230515_ya_nombrado.heic"),
        color="cyan",
        text="Ya nombrado (junto)",
    )

    # HEIC con prefijos falsos o parecidos a fechas
    create_image(
        os.path.join(conv_dir, "481516_2023_05_15_falso.heic"),
        color="pink",
        text="6 num + fecha",
    )
    create_image(
        os.path.join(conv_dir, "481516_falso.heic"), color="pink", text="6 num solos"
    )
    create_image(
        os.path.join(conv_dir, "2023_05_falso_incompleto.heic"),
        color="pink",
        text="Solo Año y Mes",
    )
    create_image(
        os.path.join(conv_dir, "05_15_falso_incompleto.heic"),
        color="pink",
        text="Solo Mes y Día",
    )

    # -----------------------------------------------------
    # 2. PRUEBAS DE RENOMBRADO
    # -----------------------------------------------------
    print("[*] Generando archivos para validación de renombrado...")
    ren_dir = os.path.join(BASE_DIR, "2_Renombrado")
    os.makedirs(ren_dir)

    # Archivo sin fecha y sin exif (debería usar fecha de modificación)
    create_image(
        os.path.join(ren_dir, "vacaciones_playa.jpg"),
        color="brown",
        text="Sin Fecha (Usa Modific.)",
    )

    # Archivo ya nombrado correctamente (debería saltarse)
    create_image(
        os.path.join(ren_dir, "2024_01_01_fiesta_fin_año.png"),
        color="orange",
        text="Ya renombrado (_)",
    )
    create_image(
        os.path.join(ren_dir, "2024-01-01_fiesta_fin_año.png"),
        color="orange",
        text="Ya renombrado (-)",
    )
    create_image(
        os.path.join(ren_dir, "2024.01.01_fiesta_fin_año.png"),
        color="orange",
        text="Ya renombrado (.)",
    )
    create_image(
        os.path.join(ren_dir, "20240215_concierto.jpg"),
        color="#ff00ff",
        text="formato renombrado (junto)",
    )

    # Archivos con prefijos falsos o parecidos a fechas
    create_image(
        os.path.join(ren_dir, "857392_2024_01_01_falso.jpg"),
        color="pink",
        text="6 num + fecha",
    )
    create_image(
        os.path.join(ren_dir, "857392_falso.jpg"), color="pink", text="6 num solos"
    )
    create_image(
        os.path.join(ren_dir, "2024_01_falso_incompleto.jpg"),
        color="pink",
        text="Solo Año y Mes",
    )
    create_image(
        os.path.join(ren_dir, "01_01_falso_incompleto.jpg"),
        color="pink",
        text="Solo Mes y Día",
    )

    # Archivo con fecha EXIF pero nombre viejo
    exif_data2 = generate_exif_with_date("2022:12:31 23:59:59")
    create_image(
        os.path.join(ren_dir, "foto_fin_ano_vieja.jpg"),
        color="blue",
        text="Con EXIF (31/12/2022)",
        exif_bytes=exif_data2,
    )

    # -----------------------------------------------------
    # 3. PRUEBAS DE DUPLICADOS
    # -----------------------------------------------------
    print("[*] Generando archivos para validación de duplicados...")
    dup_dir = os.path.join(BASE_DIR, "3_Duplicados")
    os.makedirs(dup_dir)

    # 3.1. Duplicados Exactos
    exact_dir = os.path.join(dup_dir, "Exactos")
    os.makedirs(exact_dir)

    # Grupo de 3
    create_image(
        os.path.join(exact_dir, "grupo3_orig.jpg"),
        size=(500, 500),
        color="black",
        text="Grupo 3",
    )
    for i in range(1, 3):
        shutil.copy(
            os.path.join(exact_dir, "grupo3_orig.jpg"),
            os.path.join(exact_dir, f"grupo3_copia_{i}.jpg"),
        )

    # Grupo de 4
    create_image(
        os.path.join(exact_dir, "grupo4_orig.jpg"),
        size=(600, 600),
        color="blue",
        text="Grupo 4",
    )
    for i in range(1, 4):
        shutil.copy(
            os.path.join(exact_dir, "grupo4_orig.jpg"),
            os.path.join(exact_dir, f"grupo4_copia_{i}.jpg"),
        )

    # Grupo de 5
    create_image(
        os.path.join(exact_dir, "grupo5_orig.jpg"),
        size=(700, 700),
        color="red",
        text="Grupo 5",
    )
    for i in range(1, 5):
        shutil.copy(
            os.path.join(exact_dir, "grupo5_orig.jpg"),
            os.path.join(exact_dir, f"grupo5_copia_{i}.jpg"),
        )

    # 3.2. Duplicados Visuales (Mismo contenido, diferente resolución o metadatos)
    visual_dir = os.path.join(dup_dir, "Visuales")
    os.makedirs(visual_dir)

    # Grupo de 3 visuales
    create_image(
        os.path.join(visual_dir, "grupo3_visual_1.jpg"),
        size=(1000, 1000),
        color="teal",
        text="Grupo 3 Visual",
    )
    create_image(
        os.path.join(visual_dir, "grupo3_visual_2.jpg"),
        size=(500, 500),
        color="teal",
        text="Grupo 3 Visual",
    )
    create_image(
        os.path.join(visual_dir, "grupo3_visual_3.jpg"),
        size=(800, 800),
        color="teal",
        text="Grupo 3 Visual",
    )

    # Grupo de 4 visuales
    create_image(
        os.path.join(visual_dir, "grupo4_visual_1.jpg"),
        size=(1500, 1500),
        color="yellow",
        text="Grupo 4 Visual",
    )
    create_image(
        os.path.join(visual_dir, "grupo4_visual_2.jpg"),
        size=(1200, 1200),
        color="yellow",
        text="Grupo 4 Visual",
    )
    create_image(
        os.path.join(visual_dir, "grupo4_visual_3.jpg"),
        size=(800, 800),
        color="yellow",
        text="Grupo 4 Visual",
    )
    create_image(
        os.path.join(visual_dir, "grupo4_visual_4.jpg"),
        size=(400, 400),
        color="yellow",
        text="Grupo 4 Visual",
    )

    # Grupo de 5 visuales
    create_image(
        os.path.join(visual_dir, "grupo5_visual_1.jpg"),
        size=(2000, 2000),
        color="green",
        text="Grupo 5 Visual",
    )
    create_image(
        os.path.join(visual_dir, "grupo5_visual_2.jpg"),
        size=(1500, 1500),
        color="green",
        text="Grupo 5 Visual",
    )
    create_image(
        os.path.join(visual_dir, "grupo5_visual_3.jpg"),
        size=(1000, 1000),
        color="green",
        text="Grupo 5 Visual",
    )
    create_image(
        os.path.join(visual_dir, "grupo5_visual_4.jpg"),
        size=(500, 500),
        color="green",
        text="Grupo 5 Visual",
    )
    create_image(
        os.path.join(visual_dir, "grupo5_visual_5.jpg"),
        size=(250, 250),
        color="green",
        text="Grupo 5 Visual",
    )

    # 3.3. Nombres duplicados
    name_dir = os.path.join(dup_dir, "Nombres")

    # Grupo de 3 nombres
    for folder in ["Camara_A1", "Camara_B1", "Camara_C1"]:
        os.makedirs(os.path.join(name_dir, folder), exist_ok=True)
        create_image(
            os.path.join(name_dir, folder, "IMG_0003.jpg"),
            color="cyan",
            text=f"IMG 0003 {folder}",
        )

    # Grupo de 4 nombres
    for folder in ["Carpeta_W", "Carpeta_X", "Carpeta_Y", "Carpeta_Z"]:
        os.makedirs(os.path.join(name_dir, folder), exist_ok=True)
        create_image(
            os.path.join(name_dir, folder, "DSC0004.jpg"),
            color="orange",
            text=f"DSC0004 {folder}",
        )

    # Grupo de 5 nombres
    for i in range(1, 6):
        folder = f"Lote_{i}"
        os.makedirs(os.path.join(name_dir, folder), exist_ok=True)
        create_image(
            os.path.join(name_dir, folder, "foto_comun.png"),
            color="pink",
            text=f"Foto Comun {i}",
        )

    print("\n[+] ¡Entorno de pruebas completado!")
    print(
        "Puedes ejecutar este script cada vez que necesites limpiar la carpeta y volver a empezar."
    )


if __name__ == "__main__":
    setup_test_environment()
