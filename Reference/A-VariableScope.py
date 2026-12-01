
"""
LEGB
Local, Encolsing, Global, Built-In

"""
x = 'global x'

def test ():
  # global x
  y = 'local y'
  print(y)

test()

print(x)


def outer():
  f='local f'
  def inner():
    nonlocal f
    f='inner f'
    print(f)
  inner()
  print(f)

outer()




