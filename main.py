from pyscript import display, document

def trapezoid_formula(e):
    document.getElementById('answer').innerHTML=""
    a = float(document.getElementById('base1').value)
    b = float(document.getElementById('base2').value)
    h = float(document.getElementById('height').value)
    answer = ((a + b) / 2) * h


    display(f'The Area of a Trapezoid is {answer}', target='answer')

