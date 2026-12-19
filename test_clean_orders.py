from clean_orders import clean

def test_valid_row_is_kept():
    rows = [{"order_id": "1", "product": "Mouse", "price": "20.00", "quantity": "2", "customer_email": "ali@mail.com"}]
    assert len(clean(rows)) == 1
def test_empty_email_is_rejected():
    rows = [{"order_id": "1", "product": "Mouse", "price": "20.00", "quantity": "2", "customer_email": ''}]
    assert len(clean(rows)) == 0
def test_invalid_price():
    rows = [{"order_id": "1", "product": "Mouse", "price": 'invalid', "quantity": "2", "customer_email": "ali@mail.com"}] 
    assert len(clean(rows)) == 0 
def test_negative_price():
    rows = [{"order_id": "1", "product": "Mouse", "price": "-50.0", "quantity": "2", "customer_email": "ali@mail.com"}] 
    assert len(clean(rows)) == 0 
def test_zero_quantity_is_rejected():
    rows = [{"order_id": "1", "product": "Mouse", "price": "20.00", "quantity": "0", "customer_email": "ali@mail.com"}]
    assert len(clean(rows)) == 0
def test_duplicate_row_is_removed():
    rows = [{"order_id": "1", "product": "Mouse", "price": "20.00", "quantity": "2", "customer_email": "ali@mail.com"},{"order_id": "1", "product": "Mouse", "price": "20.00", "quantity": "2", "customer_email": "ali@mail.com"}]
    assert len(clean(rows)) == 1