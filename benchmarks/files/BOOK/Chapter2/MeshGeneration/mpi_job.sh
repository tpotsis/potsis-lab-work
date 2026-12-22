#!/bin/bash
#SBATCH --account=def-statho
#SBATCH --job-name=Montreal_mesh     # Job name
#SBATCH --mail-type=END,FAIL         # Mail events (NONE, BEGIN, END, FAIL, ALL)
#SBATCH --mail-user=theodore.potsis@concordia.ca    # Where to send mail	
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=16    # number of MPI processes
#SBATCH --mem=60GB  
#SBATCH --time=3:05:00               # Time limit hrs:min:sec
#SBATCH --output=parallel_%j.log     # Standard output and error log



module load openfoam/v2312


./Allrun -parallel 16
