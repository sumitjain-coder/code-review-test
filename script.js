function validateLogin(username, password, remember) {
  return username.length > 0 && password.length >= 8;
}

const formatPrice = (value) => "₹" + value.toFixed(2);

class Cart {
  constructor() {
    this.items = [];
  }

  addItem(item) {
    this.items.push(item);
  }

  total() {
    return this.items.reduce((sum, item) => sum + item.price, 0);
  }
}
