
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".reading-checklist").forEach((list) => {
    const edition = list.dataset.edition;
    const checkboxes = Array.from(
      list.querySelectorAll('input[type="checkbox"][data-task-id]')
    );

    const progress = document.querySelector(
      `[data-progress-for="${edition}"]`
    );

    const storageKey = `interview-daily:${edition}`;

    let saved = {};

    try {
      saved = JSON.parse(localStorage.getItem(storageKey) || "{}");
    } catch {
      saved = {};
    }

    function updateProgress() {
      const completed = checkboxes.filter((box) => box.checked).length;

      if (progress) {
        progress.textContent =
          `${completed} of ${checkboxes.length} completed`;
      }
    }

    checkboxes.forEach((checkbox) => {
      const taskId = checkbox.dataset.taskId;
      checkbox.checked = saved[taskId] === true;

      checkbox.addEventListener("change", () => {
        saved[taskId] = checkbox.checked;

        try {
          localStorage.setItem(storageKey, JSON.stringify(saved));
        } catch {
          // Checklist still works for this page view if storage is unavailable.
        }

        updateProgress();
      });
    });

    updateProgress();
  });
});
