from flask import render_template,Flask
import os



app=Flask(__name__)
APPS = [
    {'id': 'terminal', 'name': 'Terminal', 'icon': 'terminal', 'color': 'bg-black'},
    {'id': 'browser', 'name': 'Food Browser', 'icon': 'globe', 'color': 'bg-blue-500'},
    {'id': 'settings', 'name': 'Settings', 'icon': 'settings', 'color': 'bg-gray-700'},
    {'id': 'cart', 'name': 'Shopping Cart', 'icon': 'shopping-cart', 'color': 'bg-orange-500'},
    {"id": "files", "name": "File Explorer", "icon": "folder", "color": "bg-yellow-600"}
]
MENU_ITEMS = [
    {'id': 1, 'name': 'Pepperoni Pizza', 'price': 14.99, 'desc': 'Classic mozzarella and pepperoni.'},
    {'id': 2, 'name': 'Truffle Burger', 'price': 12.50, 'desc': 'Gourmet beef with truffle mayo.'},
    {'id': 3, 'name': 'Spicy Tuna Roll', 'price': 18.00, 'desc': 'Fresh tuna with sriracha kick.'},
    {'id': 4, 'name': 'Veggie Supreme Pizza', 'price': 13.99, 'desc': 'Loaded with fresh garden vegetables.'},
    {'id': 5, 'name': 'Cheeseburger', 'price': 8.99, 'desc': 'Double cheese and secret sauce.'},
]
@app.route('/')
def desktop():
    return render_template('desktop.html',apps=APPS,menu=MENU_ITEMS)

@app.route('/api/files')
def get_files():
    # Lists files in the current directory
    files = os.listdir('.')
    return {"files": files}

if __name__ == '__main__':
    app.run(debug=True)
