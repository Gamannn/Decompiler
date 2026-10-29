# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  stor1 is uint256 at storage 1
  stor2 is uint256 at storage 2
  lastUpdate is uint256 at storage 3
  decayRate is uint256 at storage 4
  omegaPerEther is uint256 at storage 5
  largestRetro is uint256 at storage 6
  largestPro is uint256 at storage 7

def omegaPerEther(): # not payable
  return omegaPerEther

def largestRetro(): # not payable
  return largestRetro

def largestPro(): # not payable
  return largestPro

def owner(): # not payable
  return owner

def decayRate(): # not payable
  return decayRate

def lastUpdate(): # not payable
  return lastUpdate

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def deltaTime(): # not payable
  return (block.timestamp - lastUpdate)

def transferOwnership(address newOwner): # not payable
  require owner == caller
  owner = newOwner

def withdrawAll(): # not payable
  require owner == caller
  call owner with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def withdraw(uint256 amount): # not payable
  require owner == caller
  call owner with:
     value amount wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def getCurrentVelocity(): # not payable
  if not decayRate:
      return stor1
  if stor1:
      if stor1 >=′ 0:
          if stor1 >′ 0:
              if stor1 <′ 0:
                  return 0
              return stor1
          if stor1 >=′ 0:
              return stor1
          if stor1 <=′ 0:
              return stor1
      else:
          if stor1 <=′ 0:
              if stor1 >=′ 0:
                  return (stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate))
              if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) <=′ 0:
                  return (stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate))
          else:
              if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) >=′ 0:
                  if stor1 >=′ 0:
                      return (stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate))
                  if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) <=′ 0:
                      return (stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate))
      return 0
  else:
      return 0

def getCurrentDisplacement(): # not payable
  if not decayRate:
      return (stor2 + (block.timestamp * stor1) - (lastUpdate * stor1))
  require decayRate
  if stor1 /′ decayRate >=′ 0:
      if block.timestamp - lastUpdate <=′ stor1 /′ decayRate:
          if not decayRate:
              return (stor2 + ((block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2))
          if stor1:
              if stor1 >=′ 0:
                  if stor1 >′ 0:
                      if stor1 <′ 0:
                          return (stor2 + ((block.timestamp * stor1) - (lastUpdate * stor1) /′ 2))
                      return (stor2 + ((block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2))
                  if stor1 >=′ 0:
                      return (stor2 + ((block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2))
                  if stor1 <=′ 0:
                      return (stor2 + ((block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2))
              else:
                  if stor1 <=′ 0:
                      if stor1 >=′ 0:
                          return (stor2 + ((2 * block.timestamp * stor1) + (2 * -1 * lastUpdate * stor1) + (block.timestamp * block.timestamp * decayRate) - (lastUpdate * block.timestamp * decayRate) - (block.timestamp * lastUpdate * decayRate) + (lastUpdate * lastUpdate * decayRate) /′ 2))
                      if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) <=′ 0:
                          return (stor2 + ((2 * block.timestamp * stor1) + (2 * -1 * lastUpdate * stor1) + (block.timestamp * block.timestamp * decayRate) - (lastUpdate * block.timestamp * decayRate) - (block.timestamp * lastUpdate * decayRate) + (lastUpdate * lastUpdate * decayRate) /′ 2))
                  else:
                      if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) >=′ 0:
                          if stor1 >=′ 0:
                              return (stor2 + ((2 * block.timestamp * stor1) + (2 * -1 * lastUpdate * stor1) + (block.timestamp * block.timestamp * decayRate) - (lastUpdate * block.timestamp * decayRate) - (block.timestamp * lastUpdate * decayRate) + (lastUpdate * lastUpdate * decayRate) /′ 2))
                          if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) <=′ 0:
                              return (stor2 + ((2 * block.timestamp * stor1) + (2 * -1 * lastUpdate * stor1) + (block.timestamp * block.timestamp * decayRate) - (lastUpdate * block.timestamp * decayRate) - (block.timestamp * lastUpdate * decayRate) + (lastUpdate * lastUpdate * decayRate) /′ 2))
          return (stor2 + ((block.timestamp * stor1) - (lastUpdate * stor1) /′ 2))
      if not decayRate:
          return (stor2 + (2 * stor1 * stor1 /′ decayRate /′ 2))
      if stor1:
          if stor1 >=′ 0:
              if stor1 >′ 0:
                  if stor1 <′ 0:
                      return (stor2 + (stor1 * stor1 /′ decayRate /′ 2))
                  return (stor2 + (2 * stor1 * stor1 /′ decayRate /′ 2))
              if stor1 >=′ 0:
                  return (stor2 + (2 * stor1 * stor1 /′ decayRate /′ 2))
              if stor1 <=′ 0:
                  return (stor2 + (2 * stor1 * stor1 /′ decayRate /′ 2))
          else:
              if stor1 <=′ 0:
                  if stor1 >=′ 0:
                      return (stor2 + ((2 * stor1 * stor1 /′ decayRate) + (block.timestamp * decayRate * stor1 /′ decayRate) - (lastUpdate * decayRate * stor1 /′ decayRate) /′ 2))
                  if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) <=′ 0:
                      return (stor2 + ((2 * stor1 * stor1 /′ decayRate) + (block.timestamp * decayRate * stor1 /′ decayRate) - (lastUpdate * decayRate * stor1 /′ decayRate) /′ 2))
              else:
                  if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) >=′ 0:
                      if stor1 >=′ 0:
                          return (stor2 + ((2 * stor1 * stor1 /′ decayRate) + (block.timestamp * decayRate * stor1 /′ decayRate) - (lastUpdate * decayRate * stor1 /′ decayRate) /′ 2))
                      if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) <=′ 0:
                          return (stor2 + ((2 * stor1 * stor1 /′ decayRate) + (block.timestamp * decayRate * stor1 /′ decayRate) - (lastUpdate * decayRate * stor1 /′ decayRate) /′ 2))
      return (stor2 + (stor1 * stor1 /′ decayRate /′ 2))
  if block.timestamp - lastUpdate <=′ 0:
      if not decayRate:
          return (stor2 + ((block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2))
      if stor1:
          if stor1 >=′ 0:
              if stor1 >′ 0:
                  if stor1 <′ 0:
                      return (stor2 + ((block.timestamp * stor1) - (lastUpdate * stor1) /′ 2))
                  return (stor2 + ((block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2))
              if stor1 >=′ 0:
                  return (stor2 + ((block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2))
              if stor1 <=′ 0:
                  return (stor2 + ((block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2))
          else:
              if stor1 <=′ 0:
                  if stor1 >=′ 0:
                      return (stor2 + ((2 * block.timestamp * stor1) + (2 * -1 * lastUpdate * stor1) + (block.timestamp * block.timestamp * decayRate) - (lastUpdate * block.timestamp * decayRate) - (block.timestamp * lastUpdate * decayRate) + (lastUpdate * lastUpdate * decayRate) /′ 2))
                  if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) <=′ 0:
                      return (stor2 + ((2 * block.timestamp * stor1) + (2 * -1 * lastUpdate * stor1) + (block.timestamp * block.timestamp * decayRate) - (lastUpdate * block.timestamp * decayRate) - (block.timestamp * lastUpdate * decayRate) + (lastUpdate * lastUpdate * decayRate) /′ 2))
              else:
                  if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) >=′ 0:
                      if stor1 >=′ 0:
                          return (stor2 + ((2 * block.timestamp * stor1) + (2 * -1 * lastUpdate * stor1) + (block.timestamp * block.timestamp * decayRate) - (lastUpdate * block.timestamp * decayRate) - (block.timestamp * lastUpdate * decayRate) + (lastUpdate * lastUpdate * decayRate) /′ 2))
                      if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) <=′ 0:
                          return (stor2 + ((2 * block.timestamp * stor1) + (2 * -1 * lastUpdate * stor1) + (block.timestamp * block.timestamp * decayRate) - (lastUpdate * block.timestamp * decayRate) - (block.timestamp * lastUpdate * decayRate) + (lastUpdate * lastUpdate * decayRate) /′ 2))
      return (stor2 + ((block.timestamp * stor1) - (lastUpdate * stor1) /′ 2))
  if decayRate:
      if stor1:
          if stor1 >=′ 0:
              if stor1 <=′ 0:
                  if stor1 <′ 0:
          else:
              if stor1 <=′ 0:
                  if stor1 <′ 0:
              else:
                  if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) >=′ 0:
                      if stor1 <′ 0:
  return stor2

def spin(int256 direction) payable: 
  if -1 == direction:
      if not decayRate:
          stor1 += direction * call.value * omegaPerEther /′ 10^18
          stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
          if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
              largestRetro = -stor1
          else:
              if stor1 >′ largestPro:
                  largestPro = stor1
          log Spin(
                address from=call.value,
                int256 direction=caller,
                uint256 amount=direction)
          lastUpdate = block.timestamp
          stop
      if stor1:
          if stor1 <′ 0:
              if stor1 <=′ 0:
                  if stor1 >=′ 0:
                      if not decayRate:
                          stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                          stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
                          if -stor1 - (block.timestamp * decayRate) + (lastUpdate * decayRate) - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                              largestRetro = -stor1
                          else:
                              if stor1 >′ largestPro:
                                  largestPro = stor1
                          log Spin(
                                address from=call.value,
                                int256 direction=caller,
                                uint256 amount=direction)
                          lastUpdate = block.timestamp
                          stop
                      require decayRate
                      if stor1 /′ decayRate <′ 0:
                          if block.timestamp - lastUpdate >′ 0:
                              if decayRate:
                                  if stor1:
                              else:
                                  stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                          else:
                              if decayRate:
                                  if stor1:
                                      if stor1 >=′ 0:
                                  else:
                                      stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                                      stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                              else:
                                  stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                                  stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                                  if -stor1 - (block.timestamp * decayRate) + (lastUpdate * decayRate) - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                      largestRetro = -stor1
                      else:
                          if block.timestamp - lastUpdate >′ stor1 /′ decayRate:
                              if decayRate:
                                  if stor1:
                                      if stor1 >=′ 0:
                                  else:
                                      stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                                      stor2 += stor1 * stor1 /′ decayRate /′ 2
                              else:
                                  stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                                  stor2 += 2 * stor1 * stor1 /′ decayRate /′ 2
                                  if -stor1 - (block.timestamp * decayRate) + (lastUpdate * decayRate) - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                      largestRetro = -stor1
                          else:
                              if decayRate:
                                  if not stor1:
                                      stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                                      stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                                      if -stor1 - (block.timestamp * decayRate) + (lastUpdate * decayRate) - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                          largestRetro = -stor1
                              else:
                                  stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                                  stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                                  if -stor1 - (block.timestamp * decayRate) + (lastUpdate * decayRate) - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                      largestRetro = -stor1
                                  else:
                                      if stor1 >′ largestPro:
                                          largestPro = stor1
                  else:
                      if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) <=′ 0:
                          if not decayRate:
                              stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                              stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
                              if -stor1 - (block.timestamp * decayRate) + (lastUpdate * decayRate) - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                  largestRetro = -stor1
                              else:
                                  if stor1 >′ largestPro:
                                      largestPro = stor1
                              log Spin(
                                    address from=call.value,
                                    int256 direction=caller,
                                    uint256 amount=direction)
                              lastUpdate = block.timestamp
                              stop
                          require decayRate
                          if stor1 /′ decayRate <′ 0:
                              if block.timestamp - lastUpdate >′ 0:
                                  if decayRate:
                                      if stor1:
                              else:
                                  if decayRate:
                                      if stor1:
                                  else:
                                      stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                                      stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                          else:
                              if block.timestamp - lastUpdate >′ stor1 /′ decayRate:
                                  if decayRate:
                                      if stor1:
                                  else:
                                      stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                                      stor2 += 2 * stor1 * stor1 /′ decayRate /′ 2
                              else:
                                  if decayRate:
                                      if stor1:
                                          if stor1 >=′ 0:
                                      else:
                                          stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                                          stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                                  else:
                                      stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                                      stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                                      if -stor1 - (block.timestamp * decayRate) + (lastUpdate * decayRate) - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                          largestRetro = -stor1
                      else:
                          if not decayRate:
                              stor1 = direction * call.value * omegaPerEther /′ 10^18
                              stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
                              if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                  largestRetro = -stor1
                              else:
                                  if stor1 >′ largestPro:
                                      largestPro = stor1
                              log Spin(
                                    address from=call.value,
                                    int256 direction=caller,
                                    uint256 amount=direction)
                              lastUpdate = block.timestamp
                              stop
                          require decayRate
                          if stor1 /′ decayRate <′ 0:
                              if block.timestamp - lastUpdate >′ 0:
                                  if decayRate:
                                      if stor1:
                              else:
                                  if decayRate:
                                      if stor1:
                                  else:
                                      stor1 = direction * call.value * omegaPerEther /′ 10^18
                                      stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                          else:
                              if block.timestamp - lastUpdate >′ stor1 /′ decayRate:
                                  if decayRate:
                                      if stor1:
                                  else:
                                      stor1 = direction * call.value * omegaPerEther /′ 10^18
                                      stor2 += 2 * stor1 * stor1 /′ decayRate /′ 2
                              else:
                                  if decayRate:
                                      if stor1:
                                          if stor1 >=′ 0:
                                      else:
                                          stor1 = direction * call.value * omegaPerEther /′ 10^18
                                          stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                                  else:
                                      stor1 = direction * call.value * omegaPerEther /′ 10^18
                                      stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                                      if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                          largestRetro = -stor1
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) <′ 0:
                  if not decayRate:
                      stor1 = direction * call.value * omegaPerEther /′ 10^18
                      stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
                      if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                          largestRetro = -stor1
                      else:
                          if stor1 >′ largestPro:
                              largestPro = stor1
                      log Spin(
                            address from=call.value,
                            int256 direction=caller,
                            uint256 amount=direction)
                      lastUpdate = block.timestamp
                      stop
                  require decayRate
                  if stor1 /′ decayRate <′ 0:
                      if block.timestamp - lastUpdate >′ 0:
                          if decayRate:
                              if stor1:
                          else:
                              stor1 = direction * call.value * omegaPerEther /′ 10^18
                      else:
                          if decayRate:
                              if stor1:
                                  if stor1 >=′ 0:
                              else:
                                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                          else:
                              stor1 = direction * call.value * omegaPerEther /′ 10^18
                              stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                              if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                  largestRetro = -stor1
                  else:
                      if block.timestamp - lastUpdate >′ stor1 /′ decayRate:
                          if decayRate:
                              if stor1:
                                  if stor1 >=′ 0:
                              else:
                                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += stor1 * stor1 /′ decayRate /′ 2
                          else:
                              stor1 = direction * call.value * omegaPerEther /′ 10^18
                              stor2 += 2 * stor1 * stor1 /′ decayRate /′ 2
                              if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                  largestRetro = -stor1
                      else:
                          if decayRate:
                              if not stor1:
                                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                                  if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                      largestRetro = -stor1
                          else:
                              stor1 = direction * call.value * omegaPerEther /′ 10^18
                              stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                              if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                  largestRetro = -stor1
                              else:
                                  if stor1 >′ largestPro:
                                      largestPro = stor1
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              if stor1 >=′ 0:
                  if not decayRate:
                      stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                      stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
                      if -stor1 - (block.timestamp * decayRate) + (lastUpdate * decayRate) - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                          largestRetro = -stor1
                      else:
                          if stor1 >′ largestPro:
                              largestPro = stor1
                      log Spin(
                            address from=call.value,
                            int256 direction=caller,
                            uint256 amount=direction)
                      lastUpdate = block.timestamp
                      stop
                  require decayRate
                  if stor1 /′ decayRate <′ 0:
                      if block.timestamp - lastUpdate >′ 0:
                          if decayRate:
                              if stor1:
                      else:
                          if decayRate:
                              if stor1:
                          else:
                              stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                              stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                  else:
                      if block.timestamp - lastUpdate >′ stor1 /′ decayRate:
                          if decayRate:
                              if stor1:
                          else:
                              stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                              stor2 += 2 * stor1 * stor1 /′ decayRate /′ 2
                      else:
                          if decayRate:
                              if stor1:
                                  if stor1 >=′ 0:
                              else:
                                  stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                                  stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                          else:
                              stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                              stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                              if -stor1 - (block.timestamp * decayRate) + (lastUpdate * decayRate) - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                  largestRetro = -stor1
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) <=′ 0:
                  if decayRate:
                      require decayRate
                      if stor1 /′ decayRate <′ 0:
                          if decayRate:
                              if stor1:
                      else:
                          if block.timestamp - lastUpdate >′ stor1 /′ decayRate:
                              if decayRate:
                                  if stor1:
                          else:
                              if decayRate:
                                  if stor1:
                              else:
                                  stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                                  stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                  stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
                  if -stor1 - (block.timestamp * decayRate) + (lastUpdate * decayRate) - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                      largestRetro = -stor1
                  else:
                      if stor1 >′ largestPro:
                          largestPro = stor1
              else:
                  if decayRate:
                      require decayRate
                      if stor1 /′ decayRate <′ 0:
                          if decayRate:
                              if stor1:
                      else:
                          if block.timestamp - lastUpdate >′ stor1 /′ decayRate:
                              if decayRate:
                                  if stor1:
                          else:
                              if decayRate:
                                  if stor1:
                              else:
                                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                  stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
                  if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                      largestRetro = -stor1
                  else:
                      if stor1 >′ largestPro:
                          largestPro = stor1
              log Spin(
                    address from=call.value,
                    int256 direction=caller,
                    uint256 amount=direction)
              lastUpdate = block.timestamp
              stop
          if stor1 <=′ 0:
              if stor1 >=′ 0:
                  if not decayRate:
                      stor1 += direction * call.value * omegaPerEther /′ 10^18
                      stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
                      if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                          largestRetro = -stor1
                      else:
                          if stor1 >′ largestPro:
                              largestPro = stor1
                      log Spin(
                            address from=call.value,
                            int256 direction=caller,
                            uint256 amount=direction)
                      lastUpdate = block.timestamp
                      stop
                  require decayRate
                  if stor1 /′ decayRate <′ 0:
                      if block.timestamp - lastUpdate >′ 0:
                          if decayRate:
                              if stor1:
                                  if stor1 >=′ 0:
                              else:
                                  stor1 += direction * call.value * omegaPerEther /′ 10^18
                          else:
                              stor1 += direction * call.value * omegaPerEther /′ 10^18
                              if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                  largestRetro = -stor1
                      else:
                          if decayRate:
                              if not stor1:
                                  stor1 += direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                                  if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                      largestRetro = -stor1
                          else:
                              stor1 += direction * call.value * omegaPerEther /′ 10^18
                              stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                              if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                  largestRetro = -stor1
                              else:
                                  if stor1 >′ largestPro:
                                      largestPro = stor1
                  else:
                      if block.timestamp - lastUpdate >′ stor1 /′ decayRate:
                          if decayRate:
                              if not stor1:
                                  stor1 += direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += stor1 * stor1 /′ decayRate /′ 2
                                  if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                      largestRetro = -stor1
                          else:
                              stor1 += direction * call.value * omegaPerEther /′ 10^18
                              stor2 += 2 * stor1 * stor1 /′ decayRate /′ 2
                              if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                  largestRetro = -stor1
                              else:
                                  if stor1 >′ largestPro:
                                      largestPro = stor1
                      else:
                          if decayRate:
                              if stor1:
                                  if stor1 >=′ 0:
                                      if stor1 >′ 0:
                              else:
                                  stor1 += direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                                  if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                      largestRetro = -stor1
                                  else:
                                      if stor1 >′ largestPro:
                                          largestPro = stor1
                          else:
                              stor1 += direction * call.value * omegaPerEther /′ 10^18
                              stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                              if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) <=′ largestRetro:
                                  if stor1 >′ largestPro:
                                      largestPro = stor1
                                  else:
                                      log Spin(
                                            address from=call.value,
                                            int256 direction=caller,
                                            uint256 amount=direction)
                                      lastUpdate = block.timestamp
                              else:
                                  largestRetro = -stor1
                                  log Spin(
                                        address from=call.value,
                                        int256 direction=caller,
                                        uint256 amount=direction)
                                  lastUpdate = block.timestamp
              else:
                  if stor1 <=′ 0:
                      if not decayRate:
                          stor1 += direction * call.value * omegaPerEther /′ 10^18
                          stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
                          if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                              largestRetro = -stor1
                          else:
                              if stor1 >′ largestPro:
                                  largestPro = stor1
                          log Spin(
                                address from=call.value,
                                int256 direction=caller,
                                uint256 amount=direction)
                          lastUpdate = block.timestamp
                          stop
                      require decayRate
                      if stor1 /′ decayRate <′ 0:
                          if block.timestamp - lastUpdate >′ 0:
                              if decayRate:
                                  if stor1:
                              else:
                                  stor1 += direction * call.value * omegaPerEther /′ 10^18
                          else:
                              if decayRate:
                                  if stor1:
                                      if stor1 >=′ 0:
                                  else:
                                      stor1 += direction * call.value * omegaPerEther /′ 10^18
                                      stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                              else:
                                  stor1 += direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                                  if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                      largestRetro = -stor1
                      else:
                          if block.timestamp - lastUpdate >′ stor1 /′ decayRate:
                              if decayRate:
                                  if stor1:
                                      if stor1 >=′ 0:
                                  else:
                                      stor1 += direction * call.value * omegaPerEther /′ 10^18
                                      stor2 += stor1 * stor1 /′ decayRate /′ 2
                              else:
                                  stor1 += direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += 2 * stor1 * stor1 /′ decayRate /′ 2
                                  if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                      largestRetro = -stor1
                          else:
                              if decayRate:
                                  if not stor1:
                                      stor1 += direction * call.value * omegaPerEther /′ 10^18
                                      stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                                      if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                          largestRetro = -stor1
                              else:
                                  stor1 += direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                                  if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                      largestRetro = -stor1
                                  else:
                                      if stor1 >′ largestPro:
                                          largestPro = stor1
                  else:
                      if not decayRate:
                          stor1 = direction * call.value * omegaPerEther /′ 10^18
                          stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
                          if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                              largestRetro = -stor1
                          else:
                              if stor1 >′ largestPro:
                                  largestPro = stor1
                          log Spin(
                                address from=call.value,
                                int256 direction=caller,
                                uint256 amount=direction)
                          lastUpdate = block.timestamp
                          stop
                      require decayRate
                      if stor1 /′ decayRate <′ 0:
                          if block.timestamp - lastUpdate >′ 0:
                              if decayRate:
                                  if stor1:
                              else:
                                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                          else:
                              if decayRate:
                                  if stor1:
                                      if stor1 >=′ 0:
                                  else:
                                      stor1 = direction * call.value * omegaPerEther /′ 10^18
                                      stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                              else:
                                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                                  if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                      largestRetro = -stor1
                      else:
                          if block.timestamp - lastUpdate >′ stor1 /′ decayRate:
                              if decayRate:
                                  if stor1:
                                      if stor1 >=′ 0:
                                  else:
                                      stor1 = direction * call.value * omegaPerEther /′ 10^18
                                      stor2 += stor1 * stor1 /′ decayRate /′ 2
                              else:
                                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += 2 * stor1 * stor1 /′ decayRate /′ 2
                                  if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                      largestRetro = -stor1
                          else:
                              if decayRate:
                                  if not stor1:
                                      stor1 = direction * call.value * omegaPerEther /′ 10^18
                                      stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                                      if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                          largestRetro = -stor1
                              else:
                                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                                  if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                      largestRetro = -stor1
                                  else:
                                      if stor1 >′ largestPro:
                                          largestPro = stor1
          else:
              if stor1 >=′ 0:
                  if not decayRate:
                      stor1 += direction * call.value * omegaPerEther /′ 10^18
                      stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
                      if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                          largestRetro = -stor1
                      else:
                          if stor1 >′ largestPro:
                              largestPro = stor1
                      log Spin(
                            address from=call.value,
                            int256 direction=caller,
                            uint256 amount=direction)
                      lastUpdate = block.timestamp
                      stop
                  require decayRate
                  if stor1 /′ decayRate <′ 0:
                      if block.timestamp - lastUpdate >′ 0:
                          if decayRate:
                              if stor1:
                          else:
                              stor1 += direction * call.value * omegaPerEther /′ 10^18
                      else:
                          if decayRate:
                              if stor1:
                                  if stor1 >=′ 0:
                              else:
                                  stor1 += direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                          else:
                              stor1 += direction * call.value * omegaPerEther /′ 10^18
                              stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                              if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                  largestRetro = -stor1
                  else:
                      if block.timestamp - lastUpdate >′ stor1 /′ decayRate:
                          if decayRate:
                              if stor1:
                                  if stor1 >=′ 0:
                              else:
                                  stor1 += direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += stor1 * stor1 /′ decayRate /′ 2
                          else:
                              stor1 += direction * call.value * omegaPerEther /′ 10^18
                              stor2 += 2 * stor1 * stor1 /′ decayRate /′ 2
                              if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                  largestRetro = -stor1
                      else:
                          if decayRate:
                              if not stor1:
                                  stor1 += direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                                  if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                      largestRetro = -stor1
                          else:
                              stor1 += direction * call.value * omegaPerEther /′ 10^18
                              stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                              if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                  largestRetro = -stor1
                              else:
                                  if stor1 >′ largestPro:
                                      largestPro = stor1
              else:
                  if not decayRate:
                      stor1 = direction * call.value * omegaPerEther /′ 10^18
                      stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
                      if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                          largestRetro = -stor1
                      else:
                          if stor1 >′ largestPro:
                              largestPro = stor1
                      log Spin(
                            address from=call.value,
                            int256 direction=caller,
                            uint256 amount=direction)
                      lastUpdate = block.timestamp
                      stop
                  require decayRate
                  if stor1 /′ decayRate <′ 0:
                      if block.timestamp - lastUpdate >′ 0:
                          if decayRate:
                              if stor1:
                                  if stor1 >=′ 0:
                              else:
                                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                          else:
                              stor1 = direction * call.value * omegaPerEther /′ 10^18
                              if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                  largestRetro = -stor1
                      else:
                          if decayRate:
                              if not stor1:
                                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                                  if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                      largestRetro = -stor1
                          else:
                              stor1 = direction * call.value * omegaPerEther /′ 10^18
                              stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                              if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                  largestRetro = -stor1
                              else:
                                  if stor1 >′ largestPro:
                                      largestPro = stor1
                  else:
                      if block.timestamp - lastUpdate >′ stor1 /′ decayRate:
                          if decayRate:
                              if not stor1:
                                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += stor1 * stor1 /′ decayRate /′ 2
                                  if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                      largestRetro = -stor1
                          else:
                              stor1 = direction * call.value * omegaPerEther /′ 10^18
                              stor2 += 2 * stor1 * stor1 /′ decayRate /′ 2
                              if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                  largestRetro = -stor1
                              else:
                                  if stor1 >′ largestPro:
                                      largestPro = stor1
                      else:
                          if decayRate:
                              if stor1:
                                  if stor1 >=′ 0:
                                      if stor1 >′ 0:
                              else:
                                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                                  if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                      largestRetro = -stor1
                                  else:
                                      if stor1 >′ largestPro:
                                          largestPro = stor1
                          else:
                              stor1 = direction * call.value * omegaPerEther /′ 10^18
                              stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                              if -direction * call.value * omegaPerEther /′ 10^18 <=′ largestRetro:
                                  if stor1 >′ largestPro:
                                      largestPro = stor1
                                  else:
                                      log Spin(
                                            address from=call.value,
                                            int256 direction=caller,
                                            uint256 amount=direction)
                                      lastUpdate = block.timestamp
                              else:
                                  largestRetro = -stor1
                                  log Spin(
                                        address from=call.value,
                                        int256 direction=caller,
                                        uint256 amount=direction)
                                  lastUpdate = block.timestamp
      else:
          if not decayRate:
              stor1 = direction * call.value * omegaPerEther /′ 10^18
              stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
              if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                  largestRetro = -stor1
              else:
                  if stor1 >′ largestPro:
                      largestPro = stor1
              log Spin(
                    address from=call.value,
                    int256 direction=caller,
                    uint256 amount=direction)
              lastUpdate = block.timestamp
              stop
          require decayRate
          if stor1 /′ decayRate <′ 0:
              if block.timestamp - lastUpdate >′ 0:
                  if decayRate:
                      if stor1:
                          if stor1 >=′ 0:
                              if stor1 <=′ 0:
                                  if stor1 >=′ 0:
                                      stor1 = direction * call.value * omegaPerEther /′ 10^18
                              else:
                                  if stor1 <′ 0:
                                      stor1 = direction * call.value * omegaPerEther /′ 10^18
                          else:
                              if stor1 <=′ 0:
                                  if stor1 <′ 0:
                              else:
                                  if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) >=′ 0:
                                      if stor1 <′ 0:
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  stor1 = direction * call.value * omegaPerEther /′ 10^18
              else:
                  if not decayRate:
                      stor1 = direction * call.value * omegaPerEther /′ 10^18
                      stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                  else:
                      if stor1:
                          if stor1 <′ 0:
                              if stor1 <=′ 0:
                                  if stor1 >=′ 0:
                                      stor1 = direction * call.value * omegaPerEther /′ 10^18
                                      stor2 += (2 * block.timestamp * stor1) + (2 * -1 * lastUpdate * stor1) + (block.timestamp * block.timestamp * decayRate) - (lastUpdate * block.timestamp * decayRate) - (block.timestamp * lastUpdate * decayRate) + (lastUpdate * lastUpdate * decayRate) /′ 2
                              else:
                                  if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) >=′ 0:
                                      if stor1 <′ 0:
                                  else:
                                      stor1 = direction * call.value * omegaPerEther /′ 10^18
                                      stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                          else:
                              stor1 = direction * call.value * omegaPerEther /′ 10^18
                              if stor1 <=′ 0:
                                  if stor1 >=′ 0:
                                      stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                                      if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                          largestRetro = -stor1
                                  else:
                                      if stor1 <=′ 0:
                                          stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                                      else:
                                          stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                              else:
                                  if stor1 >=′ 0:
                                      stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                                  else:
                                      stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                                      if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                          largestRetro = -stor1
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      stor1 = direction * call.value * omegaPerEther /′ 10^18
                      stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
              if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                  largestRetro = -stor1
              else:
                  if stor1 >′ largestPro:
                      largestPro = stor1
              log Spin(
                    address from=call.value,
                    int256 direction=caller,
                    uint256 amount=direction)
              lastUpdate = block.timestamp
              stop
          if block.timestamp - lastUpdate >′ stor1 /′ decayRate:
              if not decayRate:
                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                  stor2 += 2 * stor1 * stor1 /′ decayRate /′ 2
              else:
                  if stor1:
                      if stor1 <′ 0:
                          if stor1 <=′ 0:
                              if stor1 >=′ 0:
                                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += (2 * stor1 * stor1 /′ decayRate) + (block.timestamp * decayRate * stor1 /′ decayRate) - (lastUpdate * decayRate * stor1 /′ decayRate) /′ 2
                          else:
                              if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) >=′ 0:
                                  if stor1 <′ 0:
                              else:
                                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += stor1 * stor1 /′ decayRate /′ 2
                      else:
                          stor1 = direction * call.value * omegaPerEther /′ 10^18
                          if stor1 <=′ 0:
                              if stor1 >=′ 0:
                                  stor2 += 2 * stor1 * stor1 /′ decayRate /′ 2
                                  if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                      largestRetro = -stor1
                              else:
                                  if stor1 <=′ 0:
                                      stor2 += 2 * stor1 * stor1 /′ decayRate /′ 2
                                  else:
                                      stor2 += stor1 * stor1 /′ decayRate /′ 2
                          else:
                              if stor1 >=′ 0:
                                  stor2 += 2 * stor1 * stor1 /′ decayRate /′ 2
                              else:
                                  stor2 += stor1 * stor1 /′ decayRate /′ 2
                                  if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                      largestRetro = -stor1
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                  stor2 += stor1 * stor1 /′ decayRate /′ 2
              if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                  largestRetro = -stor1
              else:
                  if stor1 >′ largestPro:
                      largestPro = stor1
              log Spin(
                    address from=call.value,
                    int256 direction=caller,
                    uint256 amount=direction)
              lastUpdate = block.timestamp
              stop
          if not decayRate:
              stor1 = direction * call.value * omegaPerEther /′ 10^18
              stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
              if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                  largestRetro = -stor1
              else:
                  if stor1 >′ largestPro:
                      largestPro = stor1
              log Spin(
                    address from=call.value,
                    int256 direction=caller,
                    uint256 amount=direction)
              lastUpdate = block.timestamp
              stop
          if not stor1:
              stor1 = direction * call.value * omegaPerEther /′ 10^18
              stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
              if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                  largestRetro = -stor1
              else:
                  if stor1 >′ largestPro:
                      largestPro = stor1
              log Spin(
                    address from=call.value,
                    int256 direction=caller,
                    uint256 amount=direction)
              lastUpdate = block.timestamp
              stop
          if stor1 <′ 0:
              if stor1 <=′ 0:
                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                  if stor1 >=′ 0:
                      stor2 += (2 * block.timestamp * stor1) + (2 * -1 * lastUpdate * stor1) + (block.timestamp * block.timestamp * decayRate) - (lastUpdate * block.timestamp * decayRate) - (block.timestamp * lastUpdate * decayRate) + (lastUpdate * lastUpdate * decayRate) /′ 2
                      if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                          largestRetro = -stor1
                  else:
                      if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) <=′ 0:
                          stor2 += (2 * block.timestamp * stor1) + (2 * -1 * lastUpdate * stor1) + (block.timestamp * block.timestamp * decayRate) - (lastUpdate * block.timestamp * decayRate) - (block.timestamp * lastUpdate * decayRate) + (lastUpdate * lastUpdate * decayRate) /′ 2
                      else:
                          stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
              else:
                  if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) <′ 0:
                      stor1 = direction * call.value * omegaPerEther /′ 10^18
                      stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                      if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                          largestRetro = -stor1
                  else:
                      if stor1 >=′ 0:
                          stor1 = direction * call.value * omegaPerEther /′ 10^18
                          stor2 += (2 * block.timestamp * stor1) + (2 * -1 * lastUpdate * stor1) + (block.timestamp * block.timestamp * decayRate) - (lastUpdate * block.timestamp * decayRate) - (block.timestamp * lastUpdate * decayRate) + (lastUpdate * lastUpdate * decayRate) /′ 2
          else:
              stor1 = direction * call.value * omegaPerEther /′ 10^18
              if stor1 <=′ 0:
                  if stor1 >=′ 0:
                      stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                      if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                          largestRetro = -stor1
                      else:
                          if stor1 >′ largestPro:
                              largestPro = stor1
                  else:
                      if stor1 <=′ 0:
                          stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                      else:
                          stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                      if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                          largestRetro = -stor1
              else:
                  if stor1 >=′ 0:
                      stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                      if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                          largestRetro = -stor1
                  else:
                      stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                      if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                          largestRetro = -stor1
                      else:
                          if stor1 >′ largestPro:
                              largestPro = stor1
      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
  require 1 == direction
  if not decayRate:
      stor1 += direction * call.value * omegaPerEther /′ 10^18
      stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
      if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
          largestRetro = -stor1
      else:
          if stor1 >′ largestPro:
              largestPro = stor1
  else:
      if stor1:
          if stor1 >=′ 0:
              if stor1 <=′ 0:
                  if stor1 >=′ 0:
                      if not decayRate:
                          stor1 += direction * call.value * omegaPerEther /′ 10^18
                          stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
                          if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                              largestRetro = -stor1
                          else:
                              if stor1 >′ largestPro:
                                  largestPro = stor1
                          log Spin(
                                address from=call.value,
                                int256 direction=caller,
                                uint256 amount=direction)
                          lastUpdate = block.timestamp
                          stop
                      require decayRate
                      if stor1 /′ decayRate <′ 0:
                          if block.timestamp - lastUpdate >′ 0:
                              if decayRate:
                                  if stor1:
                              else:
                                  stor1 += direction * call.value * omegaPerEther /′ 10^18
                          else:
                              if decayRate:
                                  if stor1:
                                      if stor1 >=′ 0:
                                  else:
                                      stor1 += direction * call.value * omegaPerEther /′ 10^18
                                      stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                              else:
                                  stor1 += direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                                  if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                      largestRetro = -stor1
                      else:
                          if block.timestamp - lastUpdate >′ stor1 /′ decayRate:
                              if decayRate:
                                  if stor1:
                                      if stor1 >=′ 0:
                                  else:
                                      stor1 += direction * call.value * omegaPerEther /′ 10^18
                                      stor2 += stor1 * stor1 /′ decayRate /′ 2
                              else:
                                  stor1 += direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += 2 * stor1 * stor1 /′ decayRate /′ 2
                                  if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                      largestRetro = -stor1
                          else:
                              if decayRate:
                                  if not stor1:
                                      stor1 += direction * call.value * omegaPerEther /′ 10^18
                                      stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                                      if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                          largestRetro = -stor1
                              else:
                                  stor1 += direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                                  if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                      largestRetro = -stor1
                                  else:
                                      if stor1 >′ largestPro:
                                          largestPro = stor1
                  else:
                      if stor1 <=′ 0:
                          if not decayRate:
                              stor1 += direction * call.value * omegaPerEther /′ 10^18
                              stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
                              if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                  largestRetro = -stor1
                              else:
                                  if stor1 >′ largestPro:
                                      largestPro = stor1
                              log Spin(
                                    address from=call.value,
                                    int256 direction=caller,
                                    uint256 amount=direction)
                              lastUpdate = block.timestamp
                              stop
                          require decayRate
                          if stor1 /′ decayRate <′ 0:
                              if block.timestamp - lastUpdate >′ 0:
                                  if decayRate:
                                      if stor1:
                              else:
                                  if decayRate:
                                      if stor1:
                                  else:
                                      stor1 += direction * call.value * omegaPerEther /′ 10^18
                                      stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                          else:
                              if block.timestamp - lastUpdate >′ stor1 /′ decayRate:
                                  if decayRate:
                                      if stor1:
                                  else:
                                      stor1 += direction * call.value * omegaPerEther /′ 10^18
                                      stor2 += 2 * stor1 * stor1 /′ decayRate /′ 2
                              else:
                                  if decayRate:
                                      if stor1:
                                          if stor1 >=′ 0:
                                      else:
                                          stor1 += direction * call.value * omegaPerEther /′ 10^18
                                          stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                                  else:
                                      stor1 += direction * call.value * omegaPerEther /′ 10^18
                                      stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                                      if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                          largestRetro = -stor1
                      else:
                          if not decayRate:
                              stor1 = direction * call.value * omegaPerEther /′ 10^18
                              stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
                              if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                  largestRetro = -stor1
                              else:
                                  if stor1 >′ largestPro:
                                      largestPro = stor1
                              log Spin(
                                    address from=call.value,
                                    int256 direction=caller,
                                    uint256 amount=direction)
                              lastUpdate = block.timestamp
                              stop
                          require decayRate
                          if stor1 /′ decayRate <′ 0:
                              if block.timestamp - lastUpdate >′ 0:
                                  if decayRate:
                                      if stor1:
                              else:
                                  if decayRate:
                                      if stor1:
                                  else:
                                      stor1 = direction * call.value * omegaPerEther /′ 10^18
                                      stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                          else:
                              if block.timestamp - lastUpdate >′ stor1 /′ decayRate:
                                  if decayRate:
                                      if stor1:
                                  else:
                                      stor1 = direction * call.value * omegaPerEther /′ 10^18
                                      stor2 += 2 * stor1 * stor1 /′ decayRate /′ 2
                              else:
                                  if decayRate:
                                      if stor1:
                                          if stor1 >=′ 0:
                                      else:
                                          stor1 = direction * call.value * omegaPerEther /′ 10^18
                                          stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                                  else:
                                      stor1 = direction * call.value * omegaPerEther /′ 10^18
                                      stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                                      if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                          largestRetro = -stor1
              else:
                  if stor1 >=′ 0:
                      if not decayRate:
                          stor1 += direction * call.value * omegaPerEther /′ 10^18
                          stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
                          if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                              largestRetro = -stor1
                          else:
                              if stor1 >′ largestPro:
                                  largestPro = stor1
                          log Spin(
                                address from=call.value,
                                int256 direction=caller,
                                uint256 amount=direction)
                          lastUpdate = block.timestamp
                          stop
                      require decayRate
                      if stor1 /′ decayRate <′ 0:
                          if block.timestamp - lastUpdate >′ 0:
                              if decayRate:
                                  if stor1:
                          else:
                              if decayRate:
                                  if stor1:
                              else:
                                  stor1 += direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                      else:
                          if block.timestamp - lastUpdate >′ stor1 /′ decayRate:
                              if decayRate:
                                  if stor1:
                              else:
                                  stor1 += direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += 2 * stor1 * stor1 /′ decayRate /′ 2
                          else:
                              if decayRate:
                                  if stor1:
                                      if stor1 >=′ 0:
                                  else:
                                      stor1 += direction * call.value * omegaPerEther /′ 10^18
                                      stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                              else:
                                  stor1 += direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                                  if -stor1 - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                      largestRetro = -stor1
                  else:
                      if not decayRate:
                          stor1 = direction * call.value * omegaPerEther /′ 10^18
                          stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
                          if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                              largestRetro = -stor1
                          else:
                              if stor1 >′ largestPro:
                                  largestPro = stor1
                          log Spin(
                                address from=call.value,
                                int256 direction=caller,
                                uint256 amount=direction)
                          lastUpdate = block.timestamp
                          stop
                      require decayRate
                      if stor1 /′ decayRate <′ 0:
                          if block.timestamp - lastUpdate >′ 0:
                              if decayRate:
                                  if stor1:
                              else:
                                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                          else:
                              if decayRate:
                                  if stor1:
                                      if stor1 >=′ 0:
                                  else:
                                      stor1 = direction * call.value * omegaPerEther /′ 10^18
                                      stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                              else:
                                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                                  if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                      largestRetro = -stor1
                      else:
                          if block.timestamp - lastUpdate >′ stor1 /′ decayRate:
                              if decayRate:
                                  if stor1:
                                      if stor1 >=′ 0:
                                  else:
                                      stor1 = direction * call.value * omegaPerEther /′ 10^18
                                      stor2 += stor1 * stor1 /′ decayRate /′ 2
                              else:
                                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += 2 * stor1 * stor1 /′ decayRate /′ 2
                                  if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                      largestRetro = -stor1
                          else:
                              if decayRate:
                                  if not stor1:
                                      stor1 = direction * call.value * omegaPerEther /′ 10^18
                                      stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                                      if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                          largestRetro = -stor1
                              else:
                                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                                  if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                      largestRetro = -stor1
                                  else:
                                      if stor1 >′ largestPro:
                                          largestPro = stor1
              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
          if stor1 <=′ 0:
              if stor1 >=′ 0:
                  if not decayRate:
                      stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                      stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
                      if -stor1 - (block.timestamp * decayRate) + (lastUpdate * decayRate) - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                          largestRetro = -stor1
                      else:
                          if stor1 >′ largestPro:
                              largestPro = stor1
                      log Spin(
                            address from=call.value,
                            int256 direction=caller,
                            uint256 amount=direction)
                      lastUpdate = block.timestamp
                      stop
                  require decayRate
                  if stor1 /′ decayRate <′ 0:
                      if block.timestamp - lastUpdate >′ 0:
                          if decayRate:
                              if stor1:
                      else:
                          if decayRate:
                              if stor1:
                          else:
                              stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                              stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                  else:
                      if block.timestamp - lastUpdate >′ stor1 /′ decayRate:
                          if decayRate:
                              if stor1:
                          else:
                              stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                              stor2 += 2 * stor1 * stor1 /′ decayRate /′ 2
                      else:
                          if decayRate:
                              if stor1:
                                  if stor1 >=′ 0:
                              else:
                                  stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                                  stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                          else:
                              stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                              stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                              if -stor1 - (block.timestamp * decayRate) + (lastUpdate * decayRate) - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                                  largestRetro = -stor1
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) <=′ 0:
                  if decayRate:
                      require decayRate
                      if stor1 /′ decayRate <′ 0:
                          if decayRate:
                              if stor1:
                      else:
                          if block.timestamp - lastUpdate >′ stor1 /′ decayRate:
                              if decayRate:
                                  if stor1:
                          else:
                              if decayRate:
                                  if stor1:
                              else:
                                  stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                                  stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                  stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
                  if -stor1 - (block.timestamp * decayRate) + (lastUpdate * decayRate) - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                      largestRetro = -stor1
                  else:
                      if stor1 >′ largestPro:
                          largestPro = stor1
              else:
                  if decayRate:
                      require decayRate
                      if stor1 /′ decayRate <′ 0:
                          if decayRate:
                              if stor1:
                      else:
                          if block.timestamp - lastUpdate >′ stor1 /′ decayRate:
                              if decayRate:
                                  if stor1:
                          else:
                              if decayRate:
                                  if stor1:
                              else:
                                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                  stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
                  if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                      largestRetro = -stor1
                  else:
                      if stor1 >′ largestPro:
                          largestPro = stor1
          else:
              if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) <′ 0:
                  if not decayRate:
                      stor1 = direction * call.value * omegaPerEther /′ 10^18
                      stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
                      if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                          largestRetro = -stor1
                      else:
                          if stor1 >′ largestPro:
                              largestPro = stor1
                      log Spin(
                            address from=call.value,
                            int256 direction=caller,
                            uint256 amount=direction)
                      lastUpdate = block.timestamp
                      stop
                  require decayRate
                  if stor1 /′ decayRate <′ 0:
                      if block.timestamp - lastUpdate >′ 0:
                          if decayRate:
                              if stor1:
                      else:
                          if decayRate:
                              if stor1:
                          else:
                              stor1 = direction * call.value * omegaPerEther /′ 10^18
                              stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                  else:
                      if block.timestamp - lastUpdate >′ stor1 /′ decayRate:
                          if decayRate:
                              if stor1:
                          else:
                              stor1 = direction * call.value * omegaPerEther /′ 10^18
                              stor2 += 2 * stor1 * stor1 /′ decayRate /′ 2
                      else:
                          if decayRate:
                              if stor1:
                                  if stor1 >=′ 0:
                              else:
                                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                                  stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                          else:
                              stor1 = direction * call.value * omegaPerEther /′ 10^18
                              stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                              if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                  largestRetro = -stor1
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              if stor1 >=′ 0:
                  if decayRate:
                      require decayRate
                      if stor1 /′ decayRate <′ 0:
                          if decayRate:
                              if stor1:
                      else:
                          if block.timestamp - lastUpdate >′ stor1 /′ decayRate:
                              if decayRate:
                                  if stor1:
                          else:
                              if decayRate:
                                  if stor1:
                              else:
                                  stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                                  stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                  stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
                  if -stor1 - (block.timestamp * decayRate) + (lastUpdate * decayRate) - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                      largestRetro = -stor1
                  else:
                      if stor1 >′ largestPro:
                          largestPro = stor1
              else:
                  if decayRate:
                      require decayRate
                      if decayRate:
                          if stor1:
                      if stor1 /′ decayRate >=′ 0:
                      else:
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) <=′ 0:
                      stor1 = stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) + (direction * call.value * omegaPerEther /′ 10^18)
                      stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
                      if -stor1 - (block.timestamp * decayRate) + (lastUpdate * decayRate) - (direction * call.value * omegaPerEther /′ 10^18) >′ largestRetro:
                          largestRetro = -stor1
                      else:
                          if stor1 >′ largestPro:
                              largestPro = stor1
                  else:
                      stor1 = direction * call.value * omegaPerEther /′ 10^18
                      stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
                      if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                          largestRetro = -stor1
                      else:
                          if stor1 >′ largestPro:
                              largestPro = stor1
      else:
          if not decayRate:
              stor1 = direction * call.value * omegaPerEther /′ 10^18
              stor2 = stor2 + (block.timestamp * stor1) - (lastUpdate * stor1)
          else:
              require decayRate
              if stor1 /′ decayRate >=′ 0:
                  if block.timestamp - lastUpdate <=′ stor1 /′ decayRate:
                      if not decayRate:
                          stor1 = direction * call.value * omegaPerEther /′ 10^18
                          stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                      else:
                          if stor1:
                              if stor1 <′ 0:
                                  if stor1 <=′ 0:
                                      if stor1 >=′ 0:
                                          stor1 = direction * call.value * omegaPerEther /′ 10^18
                                          stor2 += (2 * block.timestamp * stor1) + (2 * -1 * lastUpdate * stor1) + (block.timestamp * block.timestamp * decayRate) - (lastUpdate * block.timestamp * decayRate) - (block.timestamp * lastUpdate * decayRate) + (lastUpdate * lastUpdate * decayRate) /′ 2
                                  else:
                                      if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) >=′ 0:
                                          if stor1 <′ 0:
                                      else:
                                          stor1 = direction * call.value * omegaPerEther /′ 10^18
                                          stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                              else:
                                  stor1 = direction * call.value * omegaPerEther /′ 10^18
                                  if stor1 <=′ 0:
                                      if stor1 >=′ 0:
                                          stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                                          if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                              largestRetro = -stor1
                                      else:
                                          if stor1 <=′ 0:
                                              stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                                          else:
                                              stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                                  else:
                                      if stor1 >=′ 0:
                                          stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                                      else:
                                          stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                                          if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
                                              largestRetro = -stor1
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          stor1 = direction * call.value * omegaPerEther /′ 10^18
                          stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                  else:
                      if not decayRate:
                          stor1 = direction * call.value * omegaPerEther /′ 10^18
                          stor2 += 2 * stor1 * stor1 /′ decayRate /′ 2
                      else:
                          if stor1:
                              if stor1 <′ 0:
                                  if stor1 <=′ 0:
                                      if stor1 <′ 0:
                                  else:
                                      if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) >=′ 0:
                                          if stor1 <′ 0:
                              else:
                                  if stor1 <=′ 0:
                                      if stor1 >=′ 0:
                                          stor1 = direction * call.value * omegaPerEther /′ 10^18
                                          stor2 += 2 * stor1 * stor1 /′ decayRate /′ 2
                                  else:
                                      if stor1 <′ 0:
                                          stor1 = direction * call.value * omegaPerEther /′ 10^18
                                          stor2 += stor1 * stor1 /′ decayRate /′ 2
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          stor1 = direction * call.value * omegaPerEther /′ 10^18
                          stor2 += stor1 * stor1 /′ decayRate /′ 2
              else:
                  if block.timestamp - lastUpdate >′ 0:
                      if decayRate:
                          if stor1:
                              if stor1 >=′ 0:
                                  if stor1 <=′ 0:
                                      if stor1 <′ 0:
                              else:
                                  if stor1 <=′ 0:
                                      if stor1 <′ 0:
                                  else:
                                      if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) >=′ 0:
                                          if stor1 <′ 0:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      stor1 = direction * call.value * omegaPerEther /′ 10^18
                  else:
                      if not decayRate:
                          stor1 = direction * call.value * omegaPerEther /′ 10^18
                          stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                      else:
                          if stor1:
                              if stor1 <′ 0:
                                  if stor1 <=′ 0:
                                      if stor1 <′ 0:
                                  else:
                                      if stor1 + (block.timestamp * decayRate) - (lastUpdate * decayRate) >=′ 0:
                                          if stor1 <′ 0:
                              else:
                                  if stor1 <=′ 0:
                                      if stor1 >=′ 0:
                                          stor1 = direction * call.value * omegaPerEther /′ 10^18
                                          stor2 += (block.timestamp * 2 * stor1) - (lastUpdate * 2 * stor1) /′ 2
                                  else:
                                      if stor1 <′ 0:
                                          stor1 = direction * call.value * omegaPerEther /′ 10^18
                                          stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          stor1 = direction * call.value * omegaPerEther /′ 10^18
                          stor2 += (block.timestamp * stor1) - (lastUpdate * stor1) /′ 2
          if -direction * call.value * omegaPerEther /′ 10^18 >′ largestRetro:
              largestRetro = -stor1
          else:
              if stor1 >′ largestPro:
                  largestPro = stor1
  log Spin(
        address from=call.value,
        int256 direction=caller,
        uint256 amount=direction)
  lastUpdate = block.timestamp


