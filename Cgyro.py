import numpy
import scipy
import pyrokinetics
from pyrokinetics import Pyro, PyroScan
from pathlib import Path
Cgyro_base_directory = Path("/mnt/freia/common/projects2/codes/turbulence/hdudding/CGYRO_Data/ITB/flow_study/wMach0/D/")
pyro0 = Pyro(gk_file = Cgyro_base_directory / "0.0"/ "input.cgyro")
pyro0.load_gk_output()