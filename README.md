# Distance to long-term care

New Jersey, USA · April 2026

How far is the nearest long-term care facility for communities across New Jersey?

I divided proximity into three bands using 3 km and 8 km cutoffs in a projected coordinate system. Facility locations and roads give context to the statewide pattern. A distance band answers a planning question about proximity. Bed capacity, travel time and individual eligibility require separate data.

[![New Jersey proximity to care facilities with green, amber and red service bands](https://csinga.github.io/previews/nj-care.jpg)](https://csinga.github.io/media/nj-care.png)

[Portfolio study](https://csinga.github.io/projects/nj-care/) · [Plate 1](https://csinga.github.io/media/nj-care.png)

## Reproducible example

The map above comes from my portfolio. I wrote the Python example below with synthetic inputs to make the method inspectable. Its output describes the sample only.

Of 200 example residents, 55 live more than 8 km from the closest facility.

## Run the example

The example uses only the Python 3.11+ standard library. Run these commands from the repository root.

```sh
python care.py
python care.py example.json -o report.json
python -m unittest -v
```

[Sample input](example.json) · [Example output](result.json) · [Implementation](care.py) · [Tests](test_care.py)

## How it works

Supply projected coordinates in metres for facilities and origin triples of x, y and residents. Each origin is assigned to the nearest site by Euclidean distance, breaking ties by site ID. A distance of exactly 3 km enters the high band and exactly 8 km enters the moderate band. Shares are weighted by residents.

## Interpretation and limits

A tract centroid can misrepresent where residents live. Reproject both layers to the same suitable metre-based system. The example excludes traffic, waitlists, capacity, and eligibility.

Author · Cedric Singa
