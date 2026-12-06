const filterDialog = document.getElementById('filter-config');
const filterDialogOpen = document.getElementById('filter-open');
const filterDialogClose = document.getElementById('filter-close');

console.log(filterDialogOpen);
filterDialogOpen.addEventListener('click', () => {
    filterDialog.showModal();
});

// Close the dialog
filterDialogClose.addEventListener('click', () => {
    filterDialog.close();
});