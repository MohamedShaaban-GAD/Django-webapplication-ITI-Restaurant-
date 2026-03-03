from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
menue_elements = [
        {"id": 0,"name": "Cola", "cat": "Drinks", "price":20 , "available": True },
        {"id": 1,"name": "Big cola", "cat": "Drinks", "price":10 ,"available":True  },
        {"id": 2,"name": "Mango", "cat": "Drinks", "price":30 , "available": True  },
        {"id": 3,"name": "French Fries", "cat": "food", "price": 35 , "available": True  },
        {"id": 4,"name": "Burger", "cat": "food", "price": 120, "available" : False },
        {"id": 5,"name": "Taamia", "cat": "food", "price":15 , "available" : True },
        {"id": 6,"name": "Egyptian beans", "cat": "food", "price":15 , "available" : True  },
        {"id": 7,"name": "Shawrma", "cat": "food", "price": 60, "available" : True },
        {"id": 8,"name": "Pizza", "cat": "food", "price": 135, "available" : True },
        {"id": 9,"name": "Ice Cream", "cat": "Dessert", "price":40 , "available": False  },
        {"id": 10,"name": "Waffel", "cat": "Dessert", "price": 40, "available" : False },
        {"id": 11,"name": "Dumblings", "cat": "Dessert", "price": 60, "available" : True },
        {"id": 12,"name": "Mulin Cake", "cat": "Dessert", "price":75 , "available": True  },
        {"id": 13,"name": "Hot Chocolate", "cat": "Drinks", "price":50 , "available": False  },
        {"id": 14,"name": "Iced Latee", "cat": "Drinks", "price":55 , "available": True  },
        {"id": 15,"name": "American Coffee", "cat": "Drinks", "price":60 ,"available": True },
    ]

def menue(request):

    selected_cat = request.GET.get("cat")
    search_item = request.GET.get("search")

    filtered_items = menue_elements

    if selected_cat:
        filtered_items = [item for item in filtered_items if item["cat"].lower() == selected_cat.lower()]

    if search_item:
        filtered_items = [item for item in filtered_items if search_item.lower() in item["name"].lower()]

    categories = set(item["cat"] for item in menue_elements)

    context = {
        "restaurant_name": "ITI Restaurant",
        "menue_items": filtered_items,
        "categories": sorted(categories),
        "selected_cat": selected_cat,
        "search": search_item,
    }

    return render(request, 'base.html', context)
    # return HttpResponse("Welcome to ITI Restauarant")

def element_details(request, id):
    return HttpResponse(f'element {id}, element details: {menue_elements[id]}')