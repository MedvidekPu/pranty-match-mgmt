head_css = """
<style>
/* Globální styl pro všechny selecty */
.custom-select .q-field__native,
.custom-select .q-item__label {
    color: white !important; /* default text */
}

.custom-select.q-field--focused .q-field__native,
.custom-select.q-field--focused .q-item__label,
.custom-select.q-field--highlighted .q-field__native {
    color: black !important; /* text při výběru / focus */
}

/* Dropdown menu background */
.q-menu .q-item {
    color: black !important;
}

/* Pokud chceš změnit i pozadí menu, např. tmavé */
.q-menu {
    background: #1A1A24 !important;
}
</style>
"""