import pytest
from pydantic import ValidationError
from schemas import ExtractedExpense

def test_valid_expense():
    result= ExtractedExpense(item="pizza", amount=25, category="food")
    assert result.amount==25 

@pytest.mark.parametrize("amount",[0,-10,-25])
def test_invalid_amount(amount):
    with pytest.raises(ValidationError):
        ExtractedExpense(item="pizza", amount=amount, category="food")
        