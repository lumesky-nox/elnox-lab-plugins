"""singularity — elnox terminal backend that runs commands in a Singularity/Apptainer container.

Select it with ``terminal.backend: singularity``; the image comes from ``terminal.singularity_image``
(or ``TERMINAL_SINGULARITY_IMAGE``) and the limits from ``terminal.container_*``.
See README.md.
"""

from .provider import SingularityProvider


def register(ctx) -> None:
    ctx.register_terminal_environment_provider(SingularityProvider())
