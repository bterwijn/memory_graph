import random

def save_svg_plot(data, filename, width=800, height=600):
    lo, hi = min(data), max(data)
    span = (hi - lo) or 1
    n = max(len(data) - 1, 1)
    points = ' '.join(f'{i * width / n:.1f},{height - (v - lo) * height / span:.1f}'
                      for i, v in enumerate(data))
    #print(points)
    with open(filename, 'w') as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">'
                f'<rect width="100%" height="100%" fill="white"/>'
                f'<polyline points="{points}" fill="none" stroke="blue"/></svg>')

N = 100
value = 0
data = [value]
image = {mg.html_str('<IMG SRC="plot.svg"/>')}
for i in range(N):
    value += random.uniform(-1, 1)
    data.append(value)
    save_svg_plot(data, 'plot.svg')
