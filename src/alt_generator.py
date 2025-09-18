def alternating_even_odd():
    """Infinite generator alternating 'Парне' and 'Непарне'."""
    while True:
        yield "Парне"
        yield "Непарне"
