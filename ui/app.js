document.addEventListener("DOMContentLoaded", () => {
  // ----------------------------------------
  // TABS
  // ----------------------------------------
  const navBtns = document.querySelectorAll(".nav-btn");
  const tabPanes = document.querySelectorAll(".tab-pane");

  navBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      const target = btn.getAttribute("data-tab");
      navBtns.forEach((b) => b.classList.remove("active"));
      tabPanes.forEach((t) => (t.style.display = "none"));

      btn.classList.add("active");
      document.getElementById(`tab-${target}`).style.display = "block";

      // Toggle status panel to match current tab
      document.querySelectorAll(".status-content").forEach((el) => {
        el.style.display = "none";
      });
      const targetStatus = document.getElementById(`status-${target}`);
      if (targetStatus) {
        targetStatus.style.display = "flex";
      }
    });
  });

  // ----------------------------------------
  // THEME & LANG
  // ----------------------------------------
  const btnTheme = document.getElementById("btn-theme");
  const btnLang = document.getElementById("btn-lang");

  let isDark = true;

  btnTheme.addEventListener("click", () => {
    isDark = !isDark;
    document.documentElement.setAttribute(
      "data-theme",
      isDark ? "dark" : "light",
    );
  });

  btnLang.addEventListener("click", () => {
    const nextLang = currentLang === "en" ? "es" : "en";
    setLanguage(nextLang);
  });

  // ----------------------------------------
  // MODALS
  // ----------------------------------------
  const modalOverlay = document.getElementById("modal-overlay");
  const modalConfirm = document.getElementById("modal-confirm");
  const modalInfo = document.getElementById("modal-info");
  const modalHelp = document.getElementById("modal-help");
  const modalSuccess = document.getElementById("modal-success");
  let confirmCallback = null;

  function openModal(modal) {
    modalOverlay.style.display = "block";
    modal.style.display = "block";
  }

  function closeModal() {
    modalOverlay.style.display = "none";
    modalConfirm.style.display = "none";
    modalInfo.style.display = "none";
    modalHelp.style.display = "none";
    if (modalSuccess) modalSuccess.style.display = "none";
    confirmCallback = null;
  }

  document.querySelectorAll(".close-modal").forEach((btn) => {
    btn.addEventListener("click", closeModal);
  });

  document
    .getElementById("btn-info")
    .addEventListener("click", () => openModal(modalInfo));
  document
    .getElementById("btn-help")
    .addEventListener("click", () => openModal(modalHelp));

  function confirmAction(message, callback) {
    openModal(modalConfirm);
    document.getElementById("confirm-msg").innerText = message;
    confirmCallback = callback;
  }

  document
    .getElementById("btn-confirm-cancel")
    .addEventListener("click", closeModal);
  document.getElementById("btn-confirm-ok").addEventListener("click", () => {
    if (confirmCallback) confirmCallback();
    closeModal();
  });

  // ----------------------------------------
  // UI DYNAMICS
  // ----------------------------------------
  const chkConvertRename = document.getElementById("convert-rename");
  const convertRenameOptions = document.getElementById(
    "convert-rename-options",
  );
  chkConvertRename.addEventListener("change", () => {
    convertRenameOptions.style.display = chkConvertRename.checked
      ? "flex"
      : "none";
  });

  const dupeMethod = document.getElementById("dupe-method");
  const dupeThresholdRow = document.getElementById("dupe-threshold-row");
  dupeMethod.addEventListener("change", () => {
    dupeThresholdRow.style.display =
      dupeMethod.value === "visual" ? "flex" : "none";
  });

  // ----------------------------------------
  // LOGS & PROGRESS
  // ----------------------------------------
  let activeOpTab = "convert";

  document.querySelectorAll(".btn-stop").forEach((btn) => {
    btn.addEventListener("click", () => {
      btn.disabled = true;
      eel.stop_operation()();
    });
  });

  document.querySelectorAll(".btn-copy-logs").forEach((btn) => {
    btn.addEventListener("click", () => {
      const targetId = btn.getAttribute("data-target");
      const container = document.getElementById(targetId);
      if (container) {
        const text = Array.from(container.querySelectorAll(".log"))
          .map((el) => el.innerText)
          .join("\n");
        navigator.clipboard
          .writeText(text)
          .then(() => {
            const original = btn.innerText;
            btn.innerText = "✅";
            setTimeout(() => (btn.innerText = original), 1500);
          })
          .catch((err) => {
            console.error("Failed to copy:", err);
          });
      }
    });
  });

  window.setOperationState = function (isRunning) {
    const btnStop = document.getElementById(`btn-stop-${activeOpTab}`);
    if (btnStop) {
      btnStop.style.display = isRunning ? "block" : "none";
      btnStop.disabled = false;
    }
  };
  eel.expose(window.setOperationState, "setOperationState");

  window.addLog = function (msg, type = "normal") {
    const logsContainer = document.getElementById(`logs-${activeOpTab}`);
    if (!logsContainer) return;

    const div = document.createElement("div");
    div.className = `log ${type}`;

    let textContent = "";
    if (typeof msg === "object" && msg !== null) {
      textContent = msg[currentLang] || msg["en"] || JSON.stringify(msg);
    } else {
      textContent = msg;
    }

    const now = new Date();
    const timeStr = `[${now.getHours().toString().padStart(2, "0")}:${now.getMinutes().toString().padStart(2, "0")}:${now.getSeconds().toString().padStart(2, "0")}]`;

    div.innerHTML = `<span class="log-time">${timeStr}</span> <span class="log-msg">${textContent}</span>`;
    logsContainer.appendChild(div);
    requestAnimationFrame(() => {
      logsContainer.scrollTop = logsContainer.scrollHeight;
    });
  };
  eel.expose(window.addLog, "addLog");

  window.clearStatusPanel = function () {
    const logsContainer = document.getElementById(`logs-${activeOpTab}`);
    if (logsContainer) logsContainer.innerHTML = "";
    window.updateProgress(0);
    window.addLog({ en: "Ready.", es: "Listo." }, "info");
  };
  eel.expose(window.clearStatusPanel, "clearStatusPanel");

  window.updateProgress = function (percent) {
    const progressFill = document.getElementById(
      `progress-fill-${activeOpTab}`,
    );
    const progressText = document.getElementById(
      `progress-text-${activeOpTab}`,
    );
    if (!progressFill || !progressText) return;

    const val = Math.round(percent);
    progressFill.style.width = `${val}%`;
    progressText.innerText = `${val}%`;

    if (val >= 100) {
      progressFill.classList.add("completed");
    } else {
      progressFill.classList.remove("completed");
    }
  };
  eel.expose(window.updateProgress, "updateProgress");

  window.showCompletion = function (msg) {
    if (modalSuccess) {
      openModal(modalSuccess);
      const text =
        typeof msg === "object" && msg !== null
          ? msg[currentLang] || msg["en"]
          : msg;
      document.getElementById("success-msg").innerHTML = text;
    }
  };
  eel.expose(window.showCompletion, "showCompletion");

  // ----------------------------------------
  // PYTHON API BINDINGS
  // ----------------------------------------
  const folderPath = document.getElementById("folder-path");
  let currentFolder = null;

  document.getElementById("btn-browse").addEventListener("click", async () => {
    const folder = await eel.select_folder()();
    if (folder) {
      currentFolder = folder;
      folderPath.value = folder;
    }
  });

  function getCommonArgs() {
    return {
      folder: currentFolder,
      subfolders: document.getElementById("chk-subfolders").checked,
    };
  }

  document.getElementById("btn-start-convert").addEventListener("click", () => {
    if (!currentFolder)
      return addLog(getTranslation("err_no_folder"), "warning");
    confirmAction(getTranslation("confirm_convert"), () => {
      activeOpTab = "convert";
      const args = getCommonArgs();
      args.delOriginal = document.getElementById("convert-del-orig").checked;
      args.rename = document.getElementById("convert-rename").checked;
      args.dateFormat = document.getElementById("convert-date-format").value;
      eel.start_convert(args)();
    });
  });

  document.getElementById("btn-start-rename").addEventListener("click", () => {
    if (!currentFolder)
      return addLog(getTranslation("err_no_folder"), "warning");
    confirmAction(getTranslation("confirm_rename"), () => {
      activeOpTab = "rename";
      const args = getCommonArgs();
      args.dateFormat = document.getElementById("rename-date-format").value;
      eel.start_rename(args)();
    });
  });

  document.getElementById("btn-start-dupes").addEventListener("click", () => {
    if (!currentFolder)
      return addLog(getTranslation("err_no_folder"), "warning");
    confirmAction(getTranslation("confirm_dupes"), () => {
      activeOpTab = "dupes";
      const args = getCommonArgs();
      args.method = document.getElementById("dupe-method").value;
      args.threshold =
        parseInt(document.getElementById("dupe-threshold").value) || 10;
      args.action = document.getElementById("dupe-action").value;
      eel.start_dupes(args)();
    });
  });

  document.getElementById("btn-back-dupes").addEventListener("click", () => {
    document.getElementById("tab-dupes-results").style.display = "none";
    document.getElementById("tab-dupes").style.display = "block";
  });

  // DUPLICATE RESULTS HANDLING
  const dupesList = document.getElementById("dupes-list");
  let currentDupeGroups = [];

  window.showDupesResults = function (groups, emptyMsgObj) {
    currentDupeGroups = Array.isArray(groups) ? groups : [];
    document.getElementById("tab-dupes").style.display = "none";
    document.getElementById("tab-dupes-results").style.display = "block";

    const btnApply = document.getElementById("btn-apply-dupes");
    const instructions = document.querySelector(".dupes-instructions-text");
    const totalGroupsEl = document.getElementById("dupes-total-groups");
    const dropdownWrapper = document.querySelector(".dropdown-wrapper");

    dupesList.innerHTML = "";
    if (currentDupeGroups.length === 0) {
      btnApply.style.display = "none";
      if (instructions) instructions.style.display = "none";
      if (totalGroupsEl) totalGroupsEl.style.display = "none";
      if (dropdownWrapper) dropdownWrapper.style.display = "none";

      let htmlContent = "";
      if (emptyMsgObj) {
        const txt =
          emptyMsgObj[currentLang] ||
          emptyMsgObj["en"] ||
          JSON.stringify(emptyMsgObj);
        const icon =
          txt.includes("estadísticas") || txt.includes("Statistics")
            ? "📊"
            : "📉";

        htmlContent = `<div style="display: flex; align-items: flex-start; gap: 15px; margin-bottom: 10px;">
                            <span style="font-size: 2rem; line-height: 1;">${icon}</span>
                            <div style="color: var(--text-color); font-weight: normal; line-height: 1.5; text-align: left; font-size: 0.95rem;">
                                ${txt}
                            </div>
                         </div>`;
      } else {
        htmlContent = `<div style="display: flex; align-items: center; gap: 10px; padding: 15px 20px;">
                            <span style="font-size: 1.5rem; line-height: 1;">📉</span>
                            <h3 style="color: var(--text-color); margin: 0; font-weight: normal; opacity: 0.8; font-size: 1rem;">${getTranslation("ready")}</h3>
                         </div>`;
      }
      dupesList.innerHTML = htmlContent;
      return;
    }

    btnApply.style.display = "";
    if (instructions) instructions.style.display = "block";
    if (dropdownWrapper) dropdownWrapper.style.display = "inline-block";

    if (totalGroupsEl) {
      totalGroupsEl.style.display = "block";
      const totalMsgKey =
        currentLang === "es" ? "Total de grupos:" : "Total groups:";
      totalGroupsEl.innerText = `${totalMsgKey} ${groups.length}`;
    }

    groups.forEach((group, groupIdx) => {
      const groupDiv = document.createElement("div");
      groupDiv.className = "dupe-group";

      const groupHeader = document.createElement("div");
      groupHeader.className = "dupe-group-header";
      groupHeader.style.display = "flex";
      groupHeader.style.alignItems = "center";
      groupHeader.style.gap = "10px";
      groupHeader.style.marginBottom = "10px";

      const groupChkId = `chk-group-${groupIdx}`;
      groupHeader.innerHTML = `
        <input type="checkbox" id="${groupChkId}" checked data-group="${groupIdx}" style="width:18px; height:18px; accent-color: var(--primary);">
        <label for="${groupChkId}" style="margin: 0; cursor: pointer;"><h4 style="margin: 0;">${getTranslation("group")} ${groupIdx + 1}</h4></label>
      `;
      groupDiv.appendChild(groupHeader);

      const chk = groupHeader.querySelector("input[type='checkbox']");
      chk.addEventListener("change", (e) => {
        if (!e.target.checked) {
          groupDiv.classList.add("disabled-group");
        } else {
          groupDiv.classList.remove("disabled-group");
        }
      });

      group.items.forEach((item, itemIdx) => {
        const itemDiv = document.createElement("div");
        itemDiv.className = "dupe-item";

        const mbSize = (item.size / (1024 * 1024)).toFixed(2);

        // Use radio: the one not marked for deletion is the default kept file
        const isKept = !item.mark_delete;

        itemDiv.innerHTML = `
                    <input type="radio" name="radio-group-${groupIdx}" id="rad-${groupIdx}-${itemIdx}" value="${itemIdx}" ${isKept ? "checked" : ""} style="width: 20px; height: 20px; accent-color: var(--primary);">
                    <img src="${item.thumb_b64 || ""}" class="dupe-thumb" onerror="this.src=''; this.style.backgroundColor='#1f2937'">
                    <div class="dupe-info" style="min-width: 0;">
                        <div>
                            <strong title="${item.path.replace(/"/g, "&quot;")}" class="clickable-path" data-path="${item.path.replace(/"/g, "&quot;")}">${item.path}</strong>
                            <span title="Abrir ubicación" class="clickable-folder" data-path="${item.path.replace(/"/g, "&quot;")}" style="cursor: pointer; font-size: 1.2rem; flex-shrink: 0;">📁</span>
                        </div>
                        <span class="badge-group" style="margin-top: 5px;">
                            <span class="dupe-badge">${getTranslation("size")}: ${mbSize} MB</span>
                            <span class="dupe-badge">${getTranslation("created")}: ${item.created}</span>
                            <span class="dupe-badge">${getTranslation("resolution")}: ${item.resolution || getTranslation("res_unknown")}</span>
                        </span>
                    </div>
                `;
        groupDiv.appendChild(itemDiv);
      });
      dupesList.appendChild(groupDiv);
    });

    document.querySelectorAll(".clickable-path").forEach((el) => {
      el.addEventListener("click", () => {
        if (window.eel && window.eel.open_file) {
          window.eel.open_file(el.getAttribute("data-path"))();
        }
      });
    });
    document.querySelectorAll(".clickable-folder").forEach((el) => {
      el.addEventListener("click", () => {
        if (window.eel && window.eel.open_folder) {
          window.eel.open_folder(el.getAttribute("data-path"))();
        }
      });
    });
  };
  eel.expose(window.showDupesResults, "showDupesResults");

  function executeDupesDeletion(confirmTextKey) {
    confirmAction(getTranslation(confirmTextKey), () => {
      const toDelete = [];
      currentDupeGroups.forEach((group, groupIdx) => {
        const groupChk = document.getElementById(`chk-group-${groupIdx}`);
        if (groupChk && groupChk.checked) {
          const selectedRadio = document.querySelector(
            `input[name="radio-group-${groupIdx}"]:checked`,
          );
          // Si hay uno seleccionado (kept), agregamos el RESTO a toDelete
          const keepIdx = selectedRadio ? parseInt(selectedRadio.value) : -1;

          group.items.forEach((item, itemIdx) => {
            if (itemIdx !== keepIdx) {
              toDelete.push(item.path);
            }
          });
        }
      });
      eel.apply_dupes_deletion(toDelete)();
    });
  }

  document.getElementById("btn-apply-dupes").addEventListener("click", () => {
    executeDupesDeletion("confirm_delete_dupes");
  });

  // DROPDOWN AUTO ACTIONS LOGIC
  const btnDropdown = document.getElementById("btn-auto-action-dropdown");
  const dropdownContent = document.getElementById(
    "auto-action-dropdown-content",
  );
  if (btnDropdown && dropdownContent) {
    btnDropdown.addEventListener("click", (e) => {
      e.stopPropagation();
      dropdownContent.style.display =
        dropdownContent.style.display === "none" ? "flex" : "none";
    });

    document.addEventListener("click", () => {
      dropdownContent.style.display = "none";
    });

    document.querySelectorAll(".dropdown-item").forEach((item) => {
      item.addEventListener("click", (e) => {
        e.stopPropagation();
        dropdownContent.style.display = "none";
        const action = item.getAttribute("data-action");
        if (!currentDupeGroups || currentDupeGroups.length === 0) return;

        currentDupeGroups.forEach((group, groupIdx) => {
          let keepIdx = 0;
          let items = group.items;

          if (action === "keep_largest") {
            let maxS = -1;
            items.forEach((it, idx) => {
              if (it.size > maxS) {
                maxS = it.size;
                keepIdx = idx;
              }
            });
          } else if (action === "keep_newest") {
            let maxT = "";
            items.forEach((it, idx) => {
              let t = it.created || "";
              if (t > maxT) {
                maxT = t;
                keepIdx = idx;
              }
            });
          } else if (action === "keep_oldest") {
            let minT = "9999-99-99 99:99:99";
            items.forEach((it, idx) => {
              let t = it.created || "";
              if (t && t < minT) {
                minT = t;
                keepIdx = idx;
              }
            });
          } else if (action === "keep_highest_res") {
            let maxRes = -1;
            items.forEach((it, idx) => {
              let res = 0;
              if (it.resolution && typeof it.resolution === "string") {
                let parts = it.resolution.split("x");
                if (parts.length === 2)
                  res = parseInt(parts[0]) * parseInt(parts[1]);
              }
              if (res > maxRes) {
                maxRes = res;
                keepIdx = idx;
              }
            });
          }

          items.forEach((it, idx) => {
            it.mark_delete = idx !== keepIdx;
          });

          const radioId = `rad-${groupIdx}-${keepIdx}`;
          const radioEl = document.getElementById(radioId);
          if (radioEl) {
            radioEl.checked = true;
          }
        });

        // Prompt for confirmation and execute
        setTimeout(() => {
          executeDupesDeletion("confirm_auto_action");
        }, 100);
      });
    });
  }

  // INIT
  // On load, ask python for initial config
  setTimeout(() => {
    eel
      .get_init_config()()
      .then((config) => {
        setLanguage(config.lang || "en");
        isDark = config.theme === "dark";
        document.documentElement.setAttribute("data-theme", config.theme);

        if (config.is_production) {
          document.addEventListener("contextmenu", (event) =>
            event.preventDefault(),
          );
        }
      });
  }, 500);
});
