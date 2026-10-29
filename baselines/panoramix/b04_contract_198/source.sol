# Palkeoramix decompiler. 

def storage:
  stor0 is address at storage 0
  stor1 is mapping of uint256 at storage 1
  stor2 is mapping of uint256 at storage 2
  stor3 is mapping of uint256 at storage 3

def transferOwnership(address newOwner): # not payable
  require caller == stor0
  require newOwner
  stor0 = newOwner

def getInfo(): # not payable
  if not stor1[caller]:
      require stor3[caller] <= block.timestamp
      require stor3[caller] <= block.timestamp
      require block.timestamp - stor3[caller] % 24 * 3600 <= block.timestamp - stor3[caller]
      if block.timestamp - stor3[caller] - (block.timestamp - stor3[caller] % 24 * 3600):
          require block.timestamp - stor3[caller] - (block.timestamp - stor3[caller] % 24 * 3600)
          require not 0 / block.timestamp - stor3[caller] - (block.timestamp - stor3[caller] % 24 * 3600)
      return stor1[caller], stor2[caller], 0
  require stor1[caller]
  require 3 * stor1[caller] / stor1[caller] == 3
  require stor3[caller] <= block.timestamp
  require stor3[caller] <= block.timestamp
  require block.timestamp - stor3[caller] % 24 * 3600 <= block.timestamp - stor3[caller]
  if not block.timestamp - stor3[caller] - (block.timestamp - stor3[caller] % 24 * 3600):
      return stor1[caller], stor2[caller], 0
  require block.timestamp - stor3[caller] - (block.timestamp - stor3[caller] % 24 * 3600)
  require (block.timestamp * 3 * stor1[caller] / 100) - (stor3[caller] * 3 * stor1[caller] / 100) - (block.timestamp - stor3[caller] % 24 * 3600 * 3 * stor1[caller] / 100) / block.timestamp - stor3[caller] - (block.timestamp - stor3[caller] % 24 * 3600) == 3 * stor1[caller] / 100
  return stor1[caller], 
         stor2[caller],
         (block.timestamp * 3 * stor1[caller] / 100) - (stor3[caller] * 3 * stor1[caller] / 100) - (block.timestamp - stor3[caller] % 24 * 3600 * 3 * stor1[caller] / 100) / 24 * 3600

def withdraw(): # not payable
  if not stor1[caller]:
      require stor3[caller] <= block.timestamp
      require stor3[caller] <= block.timestamp
      require block.timestamp - stor3[caller] % 24 * 3600 <= block.timestamp - stor3[caller]
      require block.timestamp - stor3[caller] - (block.timestamp - stor3[caller] % 24 * 3600)
      require not block.timestamp - stor3[caller] - (block.timestamp - stor3[caller] % 24 * 3600)
      revert
  require stor1[caller]
  require 3 * stor1[caller] / stor1[caller] == 3
  require stor3[caller] <= block.timestamp
  require stor3[caller] <= block.timestamp
  require block.timestamp - stor3[caller] % 24 * 3600 <= block.timestamp - stor3[caller]
  require block.timestamp - stor3[caller] - (block.timestamp - stor3[caller] % 24 * 3600)
  require block.timestamp - stor3[caller] - (block.timestamp - stor3[caller] % 24 * 3600)
  require (block.timestamp * 3 * stor1[caller] / 100) - (stor3[caller] * 3 * stor1[caller] / 100) - (block.timestamp - stor3[caller] % 24 * 3600 * 3 * stor1[caller] / 100) / block.timestamp - stor3[caller] - (block.timestamp - stor3[caller] % 24 * 3600) == 3 * stor1[caller] / 100
  require (block.timestamp * 3 * stor1[caller] / 100) - (stor3[caller] * 3 * stor1[caller] / 100) - (block.timestamp - stor3[caller] % 24 * 3600 * 3 * stor1[caller] / 100) / 24 * 3600
  require stor2[caller] + ((block.timestamp * 3 * stor1[caller] / 100) - (stor3[caller] * 3 * stor1[caller] / 100) - (block.timestamp - stor3[caller] % 24 * 3600 * 3 * stor1[caller] / 100) / 24 * 3600) >= stor2[caller]
  stor2[caller] += (block.timestamp * 3 * stor1[caller] / 100) - (stor3[caller] * 3 * stor1[caller] / 100) - (block.timestamp - stor3[caller] % 24 * 3600 * 3 * stor1[caller] / 100) / 24 * 3600
  require stor3[caller] <= block.timestamp
  require block.timestamp - stor3[caller] % 24 * 3600 <= block.timestamp
  stor3[caller] = block.timestamp - (block.timestamp - stor3[caller] % 24 * 3600)
  call caller with:
     value (block.timestamp * 3 * stor1[caller] / 100) - (stor3[caller] * 3 * stor1[caller] / 100) - (block.timestamp - stor3[caller] % 24 * 3600 * 3 * stor1[caller] / 100) / 24 * 3600 wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def invest() payable: 
  require call.value > 10^16
  call stor0 with:
     value call.value / 5 wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  if stor1[caller] <= 0:
      stor3[caller] = block.timestamp
      stor1[caller] = call.value
  else:
      if not stor1[caller]:
          require stor3[caller] <= block.timestamp
          require stor3[caller] <= block.timestamp
          require block.timestamp - stor3[caller] % 24 * 3600 <= block.timestamp - stor3[caller]
          if block.timestamp - stor3[caller] - (block.timestamp - stor3[caller] % 24 * 3600):
              require block.timestamp - stor3[caller] - (block.timestamp - stor3[caller] % 24 * 3600)
              require not 0 / block.timestamp - stor3[caller] - (block.timestamp - stor3[caller] % 24 * 3600)
      else:
          require stor1[caller]
          require 3 * stor1[caller] / stor1[caller] == 3
          require stor3[caller] <= block.timestamp
          require stor3[caller] <= block.timestamp
          require block.timestamp - stor3[caller] % 24 * 3600 <= block.timestamp - stor3[caller]
          if block.timestamp - stor3[caller] - (block.timestamp - stor3[caller] % 24 * 3600):
              require block.timestamp - stor3[caller] - (block.timestamp - stor3[caller] % 24 * 3600)
              require (block.timestamp * 3 * stor1[caller] / 100) - (stor3[caller] * 3 * stor1[caller] / 100) - (block.timestamp - stor3[caller] % 24 * 3600 * 3 * stor1[caller] / 100) / block.timestamp - stor3[caller] - (block.timestamp - stor3[caller] % 24 * 3600) == 3 * stor1[caller] / 100
              if (block.timestamp * 3 * stor1[caller] / 100) - (stor3[caller] * 3 * stor1[caller] / 100) - (block.timestamp - stor3[caller] % 24 * 3600 * 3 * stor1[caller] / 100) / 24 * 3600:
                  require stor2[caller] + ((block.timestamp * 3 * stor1[caller] / 100) - (stor3[caller] * 3 * stor1[caller] / 100) - (block.timestamp - stor3[caller] % 24 * 3600 * 3 * stor1[caller] / 100) / 24 * 3600) >= stor2[caller]
                  stor2[caller] += (block.timestamp * 3 * stor1[caller] / 100) - (stor3[caller] * 3 * stor1[caller] / 100) - (block.timestamp - stor3[caller] % 24 * 3600 * 3 * stor1[caller] / 100) / 24 * 3600
                  call caller with:
                     value (block.timestamp * 3 * stor1[caller] / 100) - (stor3[caller] * 3 * stor1[caller] / 100) - (block.timestamp - stor3[caller] % 24 * 3600 * 3 * stor1[caller] / 100) / 24 * 3600 wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
      stor3[caller] = block.timestamp
      require stor1[caller] + call.value >= stor1[caller]
      stor1[caller] += call.value

def _fallback(?) payable: # default function
  require call.value > 10^16
  call stor0 with:
     value call.value / 5 wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  if stor1[caller] <= 0:
      stor3[caller] = block.timestamp
      stor1[caller] = call.value
  else:
      if not stor1[caller]:
          require stor3[caller] <= block.timestamp
          require stor3[caller] <= block.timestamp
          require block.timestamp - stor3[caller] % 24 * 3600 <= block.timestamp - stor3[caller]
          if block.timestamp - stor3[caller] - (block.timestamp - stor3[caller] % 24 * 3600):
              require block.timestamp - stor3[caller] - (block.timestamp - stor3[caller] % 24 * 3600)
              require not 0 / block.timestamp - stor3[caller] - (block.timestamp - stor3[caller] % 24 * 3600)
      else:
          require stor1[caller]
          require 3 * stor1[caller] / stor1[caller] == 3
          require stor3[caller] <= block.timestamp
          require stor3[caller] <= block.timestamp
          require block.timestamp - stor3[caller] % 24 * 3600 <= block.timestamp - stor3[caller]
          if block.timestamp - stor3[caller] - (block.timestamp - stor3[caller] % 24 * 3600):
              require block.timestamp - stor3[caller] - (block.timestamp - stor3[caller] % 24 * 3600)
              require (block.timestamp * 3 * stor1[caller] / 100) - (stor3[caller] * 3 * stor1[caller] / 100) - (block.timestamp - stor3[caller] % 24 * 3600 * 3 * stor1[caller] / 100) / block.timestamp - stor3[caller] - (block.timestamp - stor3[caller] % 24 * 3600) == 3 * stor1[caller] / 100
              if (block.timestamp * 3 * stor1[caller] / 100) - (stor3[caller] * 3 * stor1[caller] / 100) - (block.timestamp - stor3[caller] % 24 * 3600 * 3 * stor1[caller] / 100) / 24 * 3600:
                  require stor2[caller] + ((block.timestamp * 3 * stor1[caller] / 100) - (stor3[caller] * 3 * stor1[caller] / 100) - (block.timestamp - stor3[caller] % 24 * 3600 * 3 * stor1[caller] / 100) / 24 * 3600) >= stor2[caller]
                  stor2[caller] += (block.timestamp * 3 * stor1[caller] / 100) - (stor3[caller] * 3 * stor1[caller] / 100) - (block.timestamp - stor3[caller] % 24 * 3600 * 3 * stor1[caller] / 100) / 24 * 3600
                  call caller with:
                     value (block.timestamp * 3 * stor1[caller] / 100) - (stor3[caller] * 3 * stor1[caller] / 100) - (block.timestamp - stor3[caller] % 24 * 3600 * 3 * stor1[caller] / 100) / 24 * 3600 wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
      stor3[caller] = block.timestamp
      require stor1[caller] + call.value >= stor1[caller]
      stor1[caller] += call.value


