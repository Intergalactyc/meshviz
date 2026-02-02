import meshio
import numpy as numpy
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import matplotlib.tri as tri
from matplotlib.colors import SymLogNorm, Normalize

class MeshPlotter:
    def __init__(self, mesh: meshio.Mesh | list[meshio.Mesh]):
        # TODO: probably want a file reference, rather than storing all of the meshes in memory?
        if isinstance(mesh, list):
            self._meshes = mesh
        elif isinstance(mesh, meshio.Mesh):
            self._meshes = [mesh]
        else:
            raise TypeError("mesh should be a meshio.Mesh or a list thereof")

        if "time" in self._meshes[0].field_data:
            self._time = [m.field_data["time"] for m in self._meshes]
        else:
            self._time = [float(i) for i in range(len(self._meshes))]

    # TODO: computing new variables
    # TODO: plotting just the mesh (tri.Triangulation for triangles, what about non-triangular elements?)
    # TODO: plotting point data
    # TODO: plotting cell data
    # TODO: show timestep, field data
    # TODO: create figure
    # TODO: create animation
