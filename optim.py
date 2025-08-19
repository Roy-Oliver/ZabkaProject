import pandas as pd
import pyomo.environ as pyo
from amplpy import modules

# Read distance matrix
filename = "5.2 Distance Matrix Less than 3 km.xlsx"
df = pd.read_excel(filename, index_col=0)

# Add dummy vertices
#df["orig/dest"] = 0
#df.loc["orig/dest"] = 0

# Create Model
mdl = pyo.ConcreteModel()

# Sets
mdl.locations = pyo.Set(initialize=df.columns, ordered=True)

# Parameters
mdl.n = pyo.Param(initialize=len(mdl.locations))

# Decision variable
mdl.x = pyo.Var(mdl.locations * mdl.locations, domain=pyo.Boolean, initialize=0)
mdl.u = pyo.Var(mdl.locations, domain=pyo.Integers, initialize=0)

# Constraints
@mdl.Constraint(mdl.locations)
def entry(mdl, location):
    return sum(mdl.x[source, location] for source in mdl.locations if location != source) == 1

@mdl.Constraint(mdl.locations)
def exit(mdl, location):
    return sum(mdl.x[location, destination] for destination in mdl.locations if location != destination) == 1

@mdl.Constraint(mdl.locations, mdl.locations)
def mtz1(mdl, i, j):
    if i != j and 2 <= mdl.locations.ord(i) and mdl.locations.ord(j) <= mdl.n:
        return mdl.u[i] - mdl.u[j] + 1 <= (mdl.n - 1) * (1 - mdl.x[i, j])
    else:
        return pyo.Constraint.Skip

@mdl.Constraint(mdl.locations)
def mtz2(mdl, i):
    if 2 <= mdl.locations.ord(i) and mdl.locations.ord(i) <= mdl.n:
        return pyo.inequality(2, mdl.u[i], mdl.n)
    else:
        return pyo.Constraint.Skip


@mdl.Objective(sense=pyo.minimize)
def distance_obj(mdl):
    return sum(sum(df.loc[j, i] * mdl.x[i, j] for j in mdl.locations if j != i) for i in mdl.locations)




# Solve
# AMPL
solver_name = "gurobi"
solver_obj = pyo.SolverFactory(solver_name+"nl", executable=modules.find(solver_name), solve_io="nl")
res = solver_obj.solve(mdl, tee=True, options={"outlev": 1, "logfile": "log.txt", "mipgap": 1E-6})


# Gurobi
#solver_obj=pyo.SolverFactory("gurobi", solve_io="nl")
#res = solver_obj.solve(mdl, tee=True, options={"LogFile": "log.txt"})

# SCIP
#solver_obj=pyo.SolverFactory("scip", executable=r"C:\Program Files\SCIPOptSuite 9.2.1\bin\scip.exe")
#res = solver_obj.solve(mdl, tee=True, options={"heuristics/subnlp/presolveemphasis": 1})

solution = pd.DataFrame()
solution["x"] = list(mdl.x.keys())
x_values = []
for x_key in mdl.x.keys():
    x_values.append(pyo.value(mdl.x[x_key]))
solution["value"] = x_values
solution.to_excel(f"SOLUTION_{filename}no ret.xlsx")