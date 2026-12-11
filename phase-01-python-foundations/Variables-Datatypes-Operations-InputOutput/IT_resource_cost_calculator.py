from dataclasses import dataclass

@dataclass(forzen =True ,slots =True)
class InfrastuctureCost:



def main() -> None:

  try:
    server_count = int(input("Number of servers:  "))
    server_cost = float(input("Monthly cost per server:  "))
    storage_gb = float(input("Storage rewuired (GB) :  "))
    storage_rate = float(input("Cost per GB:  "))
    
    if server_count <= 0:
      raise ValueError("Server count must be positive.")
    if min(server_cost,storage_gb,storage_rate)<0:
      raise ValueError("Costs and storage cannot be negative.")

    infrastucture =InfrastucutreCost(
  
