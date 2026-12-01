

# import 10.a.Module.py will not work beacuse module do not start with digit

import my_module
import my_module  as mm

from my_module import find_index , test  # importing only func


# out  context start

import importlib.util
from pathlib import Path


module_path = Path(__file__).with_name("10.a.Module.py")
spec = importlib.util.spec_from_file_location("module_10_a", module_path)

if spec is None or spec.loader is None:
    raise ImportError(f"Cannot load module from {module_path}")

module_10_a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module_10_a)

# out of context end


bakery_items=['Cake', 'puff', 'Coke', 'Cool-Drink', 'Samosa', 'Jam-Bun'];


index1 = my_module.find_index(bakery_items,'Coke')
index2 = module_10_a.find_index(bakery_items,'Samosa')

print(index1)
print(index2)

