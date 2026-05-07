# coffee_machine.py 

class MyCoffeeOrder: 
  def __init__( 
    self,
    drink_type, 
    milk_type, 
    size, 
    ice_level,
    sweetness_level, 
    extra_shots=0
):
  # myCoffee options 
  self.drink_type = drink_type # latte, espresso, cold brew, americano, mocha
  self.milk_type = milk_type # whole milk, oat milk, almond milk, soy milk, no milk 
  self.temperature = temperature # hot, ice 
  self.ice_level = ice_level # no ice, less ice, regular ice, more ice
  self.syrup = syrup # banana, rasberry, white chocolate, caramel, vanilla, coconut, hazelnut 
  self.extra_shots = extra_shots # single shot, double shot, triple shot

def display_order(self): 
  print("~myCoffee order~") 
  print(f"Drink: {self.drink_type}") 
  print(f"Milk: {self.milk_type}")
  print(f"Temperature: {self.tempreature}")
  print(f"Ice: {self.ice_level}")
  print(f"Syrup: {self.syrup}") 
  print(f"Extra Shots: {self.extra_shots}")
  
