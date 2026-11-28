# App Features example: feature-layout
from ._anvil_designer import FeaturesLayoutTemplate
from anvil import *

class FeaturesLayout(FeaturesLayoutTemplate):
    def __init__(self, **properties):
        self.init_components(**properties)

    def open_page(self, sender, **event_args):
        open_form(sender.tag)

