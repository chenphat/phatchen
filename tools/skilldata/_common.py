"""Shared helper for skill data modules."""


def S(num, slug, title, desc, inputs, steps, output, checks, pitfalls, related=()):
    return dict(num=num, slug=slug, title=title, desc=desc, inputs=list(inputs),
                steps=list(steps), output=output, checks=list(checks),
                pitfalls=list(pitfalls), related=list(related))
