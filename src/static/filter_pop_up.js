const filterDialog = document.getElementById('filter-config');
const filterDialogOpen = document.getElementById('filter-open');
const filterDialogClose = document.getElementById('filter-close');
const sortField = document.getElementById('sort-field');
const alphabetOrderControl = document.getElementById('alphabet-order-control');
const numericOrderControl = document.getElementById('numeric-order-control');

function updateSortOrderControls() {
    const sortingByYear = sortField.value === 'year';
    alphabetOrderControl.hidden = sortingByYear;
    numericOrderControl.hidden = !sortingByYear;
}

sortField.addEventListener('change', updateSortOrderControls);
updateSortOrderControls();

console.log(filterDialogOpen);
filterDialogOpen.addEventListener('click', () => {
    filterDialog.showModal();
});

// Close the dialog
filterDialogClose.addEventListener('click', () => {
    filterDialog.close();
});