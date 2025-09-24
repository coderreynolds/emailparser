# Placeholder for paid features
# Example: regex extractors, integrations, bulk parsing

class ProFeatureLocked(Exception):
    pass

def advanced_extraction(*args, **kwargs):
    raise ProFeatureLocked(
        "This feature is only available in the Pro version. Visit <your Gumroad link> to unlock."
    )
