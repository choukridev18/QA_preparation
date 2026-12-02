# Spoilers

<details>
<summary>⚠️ Après la session</summary>

## Bug 1 — test_apply_discount_one_third
**Cause :** float exact. **Fix :** `pytest.approx(20.0)`

## Bug 2 — test_validate_discount_above_one
**Cause :** mauvaise exception. **Fix :** `pytest.raises(ValueError)`

## Bug 3 — test_final_price_no_discount
**Cause :** attendu faux (80 au lieu de 120). **Fix :** `assert result == pytest.approx(120.0)`

</details>