const translations = {
  en: {
    nav_convert: "Convert HEIC",
    nav_rename: "Rename Images",
    nav_dupes: "Find Duplicates",
    select_folder: "Select Folder:",
    folder_placeholder: "No folder selected...",
    browse: "Browse",
    include_subfolders: "Include subfolders",
    title_convert: "Convert HEIC to JPG",
    title_rename: "Rename Images (EXIF Date)",
    title_dupes: "Find Duplicates",
    del_original: "Delete original HEIC (Move to Trash)",
    rename_capture: "Rename with capture date",
    date_format: "Date Format:",
    start_convert: "Start Conversion",
    start_rename: "Start Renaming",
    search_method: "Method:",
    method_exact: "Exact (SHA-256)",
    method_visual: "Visual (pHash)",
    method_name: "By Name",
    threshold: "Visual Threshold (0-64):",
    dupe_action: "Auto Action",
    action_manual: "Manual Selection",
    action_largest: "Keep Largest Size",
    action_newest: "Keep Newest",
    action_oldest: "Keep Oldest",
    action_hires: "Keep Highest Res",
    start_dupes: "Scan Duplicates",
    dupes_results: "Duplicate Results",
    back: "Back",
    apply_deletions: "Delete Duplicates (To Trash)",
    cancel: "Cancel",
    close: "Close",
    stop: "Stop",
    ok: "OK",
    success: "Success",
    confirm: "Confirm",
    ready: "Ready.",
    help_title: "Help",
    about_title: "About",
    info_title: "📰 Information",
    help_text: `
            <p><strong>Convert HEIC:</strong> Select a folder and convert Apple HEIC formats to JPG. You can choose to delete originals and rename files with their EXIF capture date.</p></br>
            <p><strong>Rename Images:</strong> Automatically renames supported images using their EXIF capture date based on the selected format.</p></br>
            <p><strong>Find Duplicates:</strong> Scans for identical files using SHA-256 for exact matches, pHash for visual similarities, or by exact file name. Once finding duplicates, you can review groups, open folder paths, disable specific groups, and use manual or auto-selection actions to choose what to keep.</p></br>
            <p><strong>General Features:</strong> Detailed operational logs that can be copied, progress tracking allowing tasks to be stopped, and execution time statistics.</p>
        `,
    info_text: `
            <p><strong>Utilidad Imágenes Py</strong></p></br>
            <p>Version: v2.0.1</p>
            <p>Created by: <strong>Firo</strong></p>
            <p>Contact: <a href="mailto:firogv96@outlook.com">firogv96@outlook.com</a></p>
        `,
    err_no_folder: "Please select a folder first.",
    confirm_convert: "Are you sure you want to start the conversion process?",
    confirm_rename: "Are you sure you want to start the renaming process?",
    confirm_dupes: "Start searching for duplicates?",
    confirm_delete_dupes:
      "Are you sure you want to delete the selected duplicates? They will be moved to the Trash.",
    confirm_auto_action:
      "Are you sure you want to apply this auto action and delete the remaining duplicates? This will move them to the Trash.",
    dupes_instructions:
      "Select the groups to be processed and within each group, which file you want to keep. The rest will be deleted.",
    group: "Group",
    size: "Size",
    created: "Created",
    resolution: "Resolution",
    res_unknown: "Unknown",
    keep_this: "Keep this file",
    delete_this: "Delete this file",
    copy_logs: "Copy logs",
  },
  es: {
    nav_convert: "Convertir HEIC",
    nav_rename: "Renombrar Imágenes",
    nav_dupes: "Buscar Duplicados",
    select_folder: "Seleccionar Carpeta:",
    folder_placeholder: "Ninguna carpeta seleccionada...",
    browse: "Explorar",
    include_subfolders: "Incluir subcarpetas",
    title_convert: "Convertir HEIC a JPG",
    title_rename: "Renombrar Imágenes (Fecha EXIF)",
    title_dupes: "Buscar Duplicados",
    del_original: "Eliminar HEIC original (Papelera)",
    rename_capture: "Renombrar con fecha de captura",
    date_format: "Formato de Fecha:",
    start_convert: "Iniciar Conversión",
    start_rename: "Iniciar Renombrado",
    search_method: "Método:",
    method_exact: "Exacto (SHA-256)",
    method_visual: "Visual (pHash)",
    method_name: "Por Nombre",
    threshold: "Umbral Visual (0-64):",
    dupe_action: "Acción Automática",
    action_manual: "Selección Manual",
    action_largest: "Conservar Mayor Tamaño",
    action_newest: "Conservar Más Reciente",
    action_oldest: "Conservar Más Antiguo",
    action_hires: "Conservar Mayor Resolución",
    start_dupes: "Escanear Duplicados",
    dupes_results: "Resultados de Duplicados",
    back: "Volver",
    apply_deletions: "Eliminar Duplicados (Papelera)",
    cancel: "Cancelar",
    close: "Cerrar",
    stop: "Detener",
    ok: "Aceptar",
    success: "Éxito",
    confirm: "Confirmar",
    ready: "Listo.",
    help_title: "Ayuda",
    about_title: "Acerca de",
    info_title: "📰 Información",
    help_text: `
            <p><strong>Convertir HEIC:</strong> Selecciona una carpeta y convierte los formatos HEIC de Apple a JPG. Puedes borrar los originales y renombrarlos con la fecha EXIF.</p></br>
            <p><strong>Renombrar Imágenes:</strong> Renombra automáticamente las imágenes usando su fecha de captura EXIF según el formato elegido.</p></br>
            <p><strong>Buscar Duplicados:</strong> Escanea archivos idénticos usando SHA-256 para exactos, pHash para similares visuales, o por nombre. En los resultados, puedes revisar grupos, abrir carpetas, desactivar grupos concretos y usar la selección manual o acciones automáticas para elegir qué archivo conservar.</p></br>
            <p><strong>Funciones Generales:</strong> Registros de operaciones que pueden ser copiados, barras de progreso de las que puedes detener procesos y estadísticas de tiempo de ejecución.</p>
        `,
    info_text: `
            <p><strong>Utilidad Imágenes Py</strong></p></br>
            <p>Versión: v2.0.1</p>
            <p>Creado por: <strong>Firo</strong></p>
            <p>Contacto: <a href="mailto:firogv96@outlook.com">firogv96@outlook.com</a></p>
        `,
    err_no_folder: "Por favor selecciona una carpeta primero.",
    confirm_convert: "¿Estás seguro de iniciar el proceso de conversión?",
    confirm_rename: "¿Estás seguro de iniciar el proceso de renombrado?",
    confirm_dupes: "¿Iniciar búsqueda de duplicados?",
    confirm_delete_dupes:
      "¿Estás seguro de eliminar los duplicados seleccionados? Se moverán a la papelera.",
    confirm_auto_action:
      "¿Estás seguro de aplicar esta acción automática y eliminar los duplicados restantes? Se moverán a la papelera.",
    dupes_instructions:
      "Seleccione los grupos que serán procesados y dentro de cada grupo, qué archivo desea conservar. El resto serán eliminados.",
    group: "Grupo",
    size: "Tamaño",
    created: "Creado",
    resolution: "Resolución",
    res_unknown: "Desconocida",
    keep_this: "Conservar este archivo",
    delete_this: "Eliminar este archivo",
    copy_logs: "Copiar registros",
  },
};

let currentLang = "en";

function setLanguage(lang) {
  if (!translations[lang]) return;
  currentLang = lang;

  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const key = el.getAttribute("data-i18n");
    if (translations[lang][key]) {
      el.innerText = translations[lang][key];
    }
  });

  document.querySelectorAll("[data-i18n-title]").forEach((el) => {
    const key = el.getAttribute("data-i18n-title");
    if (translations[lang][key]) {
      el.title = translations[lang][key];
    }
  });

  document.querySelectorAll("[data-i18n-placeholder]").forEach((el) => {
    const key = el.getAttribute("data-i18n-placeholder");
    if (translations[lang][key]) {
      el.placeholder = translations[lang][key];
    }
  });

  const helpContent = document.getElementById("help-content");
  if (helpContent) {
    helpContent.innerHTML = translations[lang].help_text;
  }

  const infoContent = document.getElementById("info-content");
  if (infoContent) {
    infoContent.innerHTML = translations[lang].info_text;
  }
}

function getTranslation(key) {
  return translations[currentLang][key] || key;
}
