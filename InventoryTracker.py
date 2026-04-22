# Final Exam AIDI 2004 - Arjun

class InventoryTracker:
    def addItem(self, name, quantity):
        print(f"Added {quantity} of {name} to inventory.")

    def updateStock(self, item_name, new_quantity):
        """
        This method updates the quantity of an existing item in the inventory.
        """
        print(f"Updated {item_name} to {new_quantity} units.")