import yaml
from staticjinja import Site


def load_yaml(name):
    with open(f'data/{name}.yml') as f:
        return yaml.safe_load(f)


context = {
    'schedule': load_yaml('schedule'),
    'suggestions': load_yaml('suggestions'),
}

site = Site.make_site(
    outpath='build',
    staticpaths=['static'],
    contexts=[
        ('.*', lambda: {**context, **load_yaml('constants')}),
    ],
)
site.render()
