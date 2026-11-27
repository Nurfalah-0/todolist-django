/* catat. — interaksi daftar tugas */
(function () {
    "use strict";

    const getCookie = (name) => {
        const cookies = document.cookie ? document.cookie.split(";") : [];
        for (const cookie of cookies) {
            const trimmed = cookie.trim();
            if (trimmed.startsWith(name + "=")) {
                return decodeURIComponent(trimmed.slice(name.length + 1));
            }
        }
        return null;
    };

    const setText = (selector, value) => {
        document.querySelectorAll(selector).forEach((element) => {
            element.textContent = value;
        });
    };

    const updateStats = (data) => {
        if (typeof data.total === "number") {
            setText("[data-total]", data.total);
        }
        if (typeof data.completed === "number") {
            setText("[data-completed]", data.completed);
        }
        if (typeof data.active === "number") {
            setText("[data-active]", data.active);
        }
        if (typeof data.percent === "number") {
            setText("[data-percent]", data.percent);
            document.querySelectorAll("[data-progress-bar]").forEach((bar) => {
                bar.style.width = data.percent + "%";
            });
            document.querySelectorAll("[data-progress]").forEach((bar) => {
                bar.setAttribute("aria-valuenow", data.percent);
            });
        }
    };

    const announce = (message) => {
        const region = document.querySelector("[data-announcer]");
        if (!region) {
            return;
        }
        region.textContent = "";
        window.setTimeout(() => {
            region.textContent = message;
        }, 50);
    };

    const currentFilter = () => {
        const status = new URLSearchParams(window.location.search).get("status");
        return ["active", "done"].includes(status) ? status : "all";
    };

    const showDynamicEmpty = () => {
        const empty = document.querySelector("[data-empty-dynamic]");
        if (!empty) {
            return;
        }
        const hasTasks = document.querySelector("[data-task-list] .task");
        empty.hidden = Boolean(hasTasks);
    };

    /* Toggle selesai tanpa reload; form tetap berfungsi tanpa JavaScript. */
    document.querySelectorAll("[data-toggle-form]").forEach((form) => {
        form.addEventListener("submit", async (event) => {
            if (!window.fetch) {
                return;
            }
            event.preventDefault();

            if (form.dataset.busy === "true") {
                return;
            }

            const button = form.querySelector(".task-check");
            const row = form.closest(".task");
            const token =
                form.querySelector("[name=csrfmiddlewaretoken]")?.value ||
                getCookie("csrftoken");
            const title = row?.dataset.title || "";

            form.dataset.busy = "true";
            button?.classList.add("is-busy");

            try {
                const response = await fetch(form.action, {
                    method: "POST",
                    credentials: "same-origin",
                    headers: {
                        "X-Requested-With": "XMLHttpRequest",
                        "X-CSRFToken": token,
                    },
                });

                if (!response.ok) {
                    throw new Error("Permintaan gagal: " + response.status);
                }

                const data = await response.json();
                const done = Boolean(data.is_completed);

                row?.classList.toggle("is-done", done);
                if (button) {
                    button.setAttribute("aria-pressed", done ? "true" : "false");
                    button.setAttribute(
                        "aria-label",
                        (done ? "Tandai belum selesai: " : "Tandai selesai: ") + title
                    );
                }

                updateStats(data);
                announce(done ? "Tugas ditandai selesai." : "Tugas dibuka kembali.");

                const filter = currentFilter();
                const remainsVisible =
                    filter === "all" ||
                    (filter === "active" && !done) ||
                    (filter === "done" && done);

                if (!remainsVisible && row) {
                    window.setTimeout(() => {
                        row.classList.add("is-leaving");
                        window.setTimeout(() => {
                            row.remove();
                            showDynamicEmpty();
                        }, 230);
                    }, 350);
                }
            } catch (error) {
                console.error(error);
                window.location.reload();
            } finally {
                form.dataset.busy = "false";
                button?.classList.remove("is-busy");
            }
        });
    });

    /* Pesan sukses bisa ditutup dan hilang sendiri. */
    document.querySelectorAll(".flash").forEach((flash) => {
        const dismiss = () => {
            flash.classList.add("is-hiding");
            window.setTimeout(() => flash.remove(), 220);
        };

        flash.querySelector(".flash-close")?.addEventListener("click", dismiss);
        const timer = window.setTimeout(dismiss, 7000);
        const pause = () => window.clearTimeout(timer);
        flash.addEventListener("mouseenter", pause);
        flash.addEventListener("focusin", pause);
    });

    /* Pintasan keyboard: N untuk tugas baru, / untuk cari, Esc untuk bersihkan. */
    const composerInput = document.querySelector("[data-composer-input]");
    const searchInput = document.getElementById("search-input");

    document.addEventListener("keydown", (event) => {
        if (event.metaKey || event.ctrlKey || event.altKey) {
            return;
        }

        const target = event.target;
        const isTyping =
            target &&
            (target.tagName === "INPUT" ||
                target.tagName === "TEXTAREA" ||
                target.isContentEditable);

        if (isTyping) {
            if (event.key === "Escape") {
                if (target === searchInput) {
                    const clearLink = document.querySelector(".search-clear");
                    if (clearLink) {
                        window.location.href = clearLink.href;
                        return;
                    }
                }
                target.blur();
            }
            return;
        }

        if (event.key.toLowerCase() === "n" && composerInput) {
            event.preventDefault();
            composerInput.focus();
            composerInput.scrollIntoView({ block: "center", behavior: "smooth" });
        }

        if (event.key === "/" && searchInput) {
            event.preventDefault();
            searchInput.focus();
        }
    });
})();
