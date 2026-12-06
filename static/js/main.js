"use strict";

/* CYBER LAB - Main JavaScript */

document.addEventListener("DOMContentLoaded", function () {

    // تشغيل القوائم القابلة للفتح والإغلاق
    const menuButtons = document.querySelectorAll("[data-menu-toggle]");

    menuButtons.forEach(function (button) {
        button.addEventListener("click", function () {
            const targetId = button.getAttribute("data-menu-toggle");
            const target = document.getElementById(targetId);

            if (!target) return;

            const isOpen = button.getAttribute("aria-expanded") === "true";

            button.setAttribute("aria-expanded", String(!isOpen));
            target.hidden = isOpen;
        });
    });

    // إظهار رسائل التنبيه
    document.querySelectorAll("[data-dismiss]").forEach(function (button) {
        button.addEventListener("click", function () {
            const target = button.closest(".alert");

            if (target) {
                target.remove();
            }
        });
    });

    // تأكيد العمليات قبل تنفيذها
    document.querySelectorAll("[data-confirm]").forEach(function (element) {
        element.addEventListener("click", function (event) {
            const message = element.getAttribute("data-confirm");

            if (message && !window.confirm(message)) {
                event.preventDefault();
            }
        });
    });

    // تحديث السنة تلقائياً
    document.querySelectorAll("[data-current-year]").forEach(function (element) {
        element.textContent = new Date().getFullYear();
    });

});
