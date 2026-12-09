const deleteConfirmation = document.querySelector("#delete-confirmation");

if (deleteConfirmation) {
    let pendingForm = null;
    let pendingSubmitter = null;
    let confirmedForm = null;

    document.addEventListener("submit", (event) => {
        const form = event.target;
        if (!(form instanceof HTMLFormElement)) {
            return;
        }

        if (confirmedForm === form) {
            confirmedForm = null;
            return;
        }

        const submitter = event.submitter || null;
        const actionUrl = new URL(
            submitter && submitter.formAction ? submitter.formAction : form.action,
            window.location.href
        );
        if (!actionUrl.pathname.startsWith("/remove/") && actionUrl.pathname !== "/remove_references") {
            return;
        }

        event.preventDefault();
        pendingForm = form;
        pendingSubmitter = submitter;
        deleteConfirmation.showModal();
    });

    deleteConfirmation.querySelector("[data-cancel-delete]").addEventListener("click", () => {
        pendingForm = null;
        pendingSubmitter = null;
        deleteConfirmation.close();
    });

    deleteConfirmation.querySelector("[data-confirm-delete]").addEventListener("click", () => {
        if (!pendingForm) {
            return;
        }

        const form = pendingForm;
        const submitter = pendingSubmitter;
        pendingForm = null;
        pendingSubmitter = null;
        confirmedForm = form;
        deleteConfirmation.close();

        if (submitter) {
            form.requestSubmit(submitter);
        } else {
            form.requestSubmit();
        }
    });

    deleteConfirmation.addEventListener("cancel", () => {
        pendingForm = null;
        pendingSubmitter = null;
    });
}
