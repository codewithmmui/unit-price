from calculator import calculate

def test_sample():
    assert str(calculate('12', '8')) == '1.5'

if __name__ == '__main__':
    test_sample()
    print('test passed')
