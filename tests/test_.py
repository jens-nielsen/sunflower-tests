
import sunflower.maker as maker
import sunflower.fibonacci as fibonacci 

def test_end_to_end():
    rank = 0
    sunflower = maker.make_sunflower(rank)
    with open("sunflower.svg", 'w') as file:
        file.write(sunflower)
    print("Output written to sunflower.svg")
    reference = open("./tests/data/sunflower-expected.svg", "r")
    output = open("./sunflower.svg", "r")
    assert output.read() == reference.read()

def test_fibonacci_fn():
    n = 1
    a, b = 0, 1
    for i in range(n-2):
        c = b + a
        a = b 
        b = c
        print(b)

    assert fibonacci.fibonacci(n) == b