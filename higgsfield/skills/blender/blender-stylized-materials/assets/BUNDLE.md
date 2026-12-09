# Bundle Contents

## Installable implementation

[stylized-materials-addon.zip](stylized-materials-addon.zip) contains addon version 0.4.2, with extension identifier anime_shader_studio and display name Anime Shader Studio. Its manifest requires Blender 5.2.0 or later. The materials target EEVEE. The archive is the installable extension; the outer starter-kit ZIP is a delivery container.

This edition reuses the existing implementation and its texture-driver persistence correction. It exposes eleven self-authored styles: cel shading, painted background, pencil hatching, halftone dots, painted surfaces, graphic metal, emission, dry brush, watercolor, canvas paint, and comic print. Four geometry-brush presets requiring a separately supplied, unlicensed-for-redistribution asset are not included. Procedural painterly surfaces remain available.

## Materials and previews

[materials.blend](materials.blend) contains the original shared base templates. The addon's preset application builds the complete styles and their controls from these templates. [cube-demo.blend](cube-demo.blend) is an existing editable procedural cube demonstration; it is not an eleven-style gallery. [cube-preview.png](cube-preview.png) is its previously produced visual reference. The previews directory contains a rendered thumbnail for each of the eleven included styles, matching the library's preset identifiers.

The core library and cube file were inspected for image and library dependencies. They contain no external image texture nodes, linked libraries, or packed external image assets. Earlier demonstration files that embed the supplied brush atlas are excluded. No asset extraction or network download is required for the included styles.

## License and validation scope

The addon's source code is supplied under GPL-3.0-or-later with its full license text inside the installable archive. The material library carries its original project provenance and notices. This bundle does not relicense external assets or certify all possible uses of future user-supplied textures.

The existing implementation has prior native Blender 5.2 checks; the new packaging edition receives source, dependency, and archive checks. Those checks do not establish a fresh installation or render of version 0.4.2 on the recipient's machine. Confirm the installed release and a visible material result during onboarding.
