# Palkeoramix decompiler. 

def storage:
  stor0 is address at storage 0

def destroy(): # not payable
  require caller == stor0
  selfdestruct(stor0)

def _fallback(?) payable: # default function
  log EventSeeAmount(uint256 amount=33)


