# Spoilers

<details>
<summary>⚠️ Après la session</summary>

## Bug 1 — test_line_total_with_decimals
**Fix :** `assert result == 29.97` (ou `pytest.approx(29.97)`)

## Bug 2 — test_validate_quantity_zero
**Fix :** `pytest.raises(ValueError)`

## Bug 3 — test_shipping_free_above_threshold
**Fix :** `assert shipping_fee(60.0) == 0.0`

</details>