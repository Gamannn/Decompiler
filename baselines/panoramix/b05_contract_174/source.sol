# Palkeoramix decompiler. 

const RESERVED_TOKENS_ANGLE = 10000000 * 10^18
const HARDCAP_TOKENS_ICO = 70000000 * 10^18
const HARDCAP_TOKENS_PRE_ICO = 10000000 * 10^18
const RESERVED_TOKENS_BACE_TEAM = 20000000 * 10^18
const PREICO_BONUS = 20
const BACE_ETH = 1800

def storage:
  paused is uint8 at storage 0 offset 160
  owner is address at storage 0
  whitelistAddress is address at storage 1
  maxInvestments is uint256 at storage 2
  stor3 is uint256 at storage 3
  stor4 is uint8 at storage 4
  stor4 is address at storage 4 offset 8
  preIcoStartTime is uint256 at storage 5
  preIcoFinishTime is uint256 at storage 6
  icoStartTime is uint256 at storage 7
  stor8 is uint256 at storage 8
  stor9 is uint8 at storage 9
  backendWalletAddress is address at storage 9 offset 8
  stor10 is address at storage 10
  guardInterval is uint256 at storage 11
  stor12 is mapping of uint256 at storage 12
  preIcoInvestors is array of address at storage 13
  icoInvestors is mapping of uint256 at storage 14
  icoInvestors is array of address at storage 15
  preIcoTotalCollected is uint256 at storage 16
  icoTotalCollected is uint256 at storage 17
  preIcoTokenHolders is mapping of uint256 at storage 18
  preIcoTokenHolders is array of address at storage 19
  stor20 is mapping of uint256 at storage 20
  icoTokenHolders is array of address at storage 21
  minCap is uint256 at storage 22
  hardCapPreIco is uint256 at storage 23
  hardCapIco is uint256 at storage 24
  preIcoSoldTokens is uint256 at storage 25
  icoSoldTokens is uint256 at storage 26
  exchangeRatePreIco is uint256 at storage 27
  exchangeRateIco is uint256 at storage 28
  stor29 is uint8 at storage 29

def getBackendWallet(): # not payable
  return backendWalletAddress

def icoInvestorsAddresses(uint256 _param1): # not payable
  require _param1 < icoInvestors.length
  return icoInvestors[_param1]

def exchangeRateIco(): # not payable
  return exchangeRateIco

def maxInvestments(): # not payable
  return maxInvestments

def getIcoTokenHoldersAddressesCount(): # not payable
  return icoTokenHolders.length

def preIcoInvestorsAddresses(uint256 _param1): # not payable
  require _param1 < preIcoInvestors.length
  return preIcoInvestors[_param1]

def preIcoTokenHoldersAddresses(uint256 _param1): # not payable
  require _param1 < preIcoTokenHolders.length
  return preIcoTokenHolders[_param1]

def guardInterval(): # not payable
  return guardInterval

def preIcoFinishTime(): # not payable
  return preIcoFinishTime

def preIcoSoldTokens(): # not payable
  return preIcoSoldTokens

def preIcoTokenHolders(address _param1): # not payable
  return preIcoTokenHolders[_param1]

def exchangeRatePreIco(): # not payable
  return exchangeRatePreIco

def minCap(): # not payable
  return minCap

def icoSoldTokens(): # not payable
  return icoSoldTokens

def getPreIcoTokenHoldersAddressesCount(): # not payable
  return preIcoTokenHolders.length

def paused(): # not payable
  return bool(paused)

def hardCapIco(): # not payable
  return hardCapIco

def hardCapPreIco(): # not payable
  return hardCapPreIco

def icoTokenHoldersAddresses(uint256 _param1): # not payable
  require _param1 < icoTokenHolders.length
  return icoTokenHolders[_param1]

def owner(): # not payable
  return owner

def getPreIcoInvestorsAddressesCount(): # not payable
  return preIcoInvestors.length

def preIcoStartTime(): # not payable
  return preIcoStartTime

def getIcoInvestorsAddressesCount(): # not payable
  return icoInvestors.length

def whitelist(): # not payable
  return whitelistAddress

def preIcoTotalCollected(): # not payable
  return preIcoTotalCollected

def icoInvestors(address _param1): # not payable
  return icoInvestors[_param1]

def icoTotalCollected(): # not payable
  return icoTotalCollected

def icoStartTime(): # not payable
  return icoStartTime

#
#  Regular functions
#

def isPreIcoFinish(): # not payable
  return (block.timestamp > preIcoFinishTime)

def unpause(): # not payable
  require owner == caller
  require paused
  paused = 0
  log Unpause()

def pause(): # not payable
  require owner == caller
  require not paused
  paused = 1
  log Pause()

def guardIntervalFinished(): # not payable
  require guardInterval + stor8 >= stor8
  return (block.timestamp > guardInterval + stor8)

def setWithdrawalWallet(address _withdrawalWallet): # not payable
  require owner == caller
  require _withdrawalWallet
  stor10 = _withdrawalWallet

def setBackendWallet(address _backendWallet): # not payable
  require owner == caller
  require _backendWallet
  backendWalletAddress = _backendWallet

def isIcoStage(): # not payable
  if not stor9:
      return bool(stor9)
  if block.timestamp <= icoStartTime:
      return (block.timestamp > icoStartTime)
  return (block.timestamp < stor8)

def setMinCap(uint256 _newMinCap): # not payable
  require owner == caller
  require uint8(stor4.field_0)
  require block.timestamp < preIcoFinishTime
  minCap = _newMinCap

def setIcoHardCap(uint256 _newIcoHardCap): # not payable
  require owner == caller
  require uint8(stor4.field_0)
  require block.timestamp < preIcoFinishTime
  require _newIcoHardCap > hardCapPreIco
  hardCapIco = _newIcoHardCap

def setPreIcoHardCap(uint256 _newPreIcoHardCap): # not payable
  require owner == caller
  require uint8(stor4.field_0)
  require block.timestamp < preIcoFinishTime
  require _newPreIcoHardCap <= hardCapIco
  hardCapPreIco = _newPreIcoHardCap

def burnUnsoldTokens(): # not payable
  require owner == caller
  require stor9
  require block.timestamp > stor8
  require ext_code.size(address(stor4.field_8))
  call address(stor4.field_8).burnFromIco() with:
       gas gas_remaining - 710 wei
  require ext_call.success
  stor29 = 1

def tokensRemainingIco(): # not payable
  if stor29:
      return 0
  if block.timestamp <= preIcoFinishTime:
      if hardCapPreIco <= hardCapIco:
          if icoSoldTokens <= hardCapIco - hardCapPreIco:
              return (hardCapIco - hardCapPreIco - icoSoldTokens)
  else:
      if icoSoldTokens <= hardCapIco:
          if preIcoSoldTokens <= hardCapIco - icoSoldTokens:
              return (hardCapIco - icoSoldTokens - preIcoSoldTokens)
  revert

def refund(): # not payable
  require stor9
  require block.timestamp > stor8
  require preIcoSoldTokens + icoSoldTokens >= icoSoldTokens
  require preIcoSoldTokens + icoSoldTokens < minCap
  require guardInterval + stor8 >= stor8
  require block.timestamp <= guardInterval + stor8
  require stor12[caller] + icoInvestors[caller] >= icoInvestors[caller]
  require stor20[caller] + preIcoTokenHolders[caller] >= preIcoTokenHolders[caller]
  require stor12[caller] + icoInvestors[caller] > 0
  require stor20[caller] + preIcoTokenHolders[caller] > 0
  stor12[caller] = 0
  icoInvestors[caller] = 0
  preIcoTokenHolders[caller] = 0
  stor20[caller] = 0
  call caller with:
     value stor12[caller] + icoInvestors[caller] wei
       gas 2300 * is_zero(value) wei
  require ext_call.success
  require ext_code.size(address(stor4.field_8))
  call address(stor4.field_8).refund(address _tokenAddress, uint256 _amount) with:
       gas gas_remaining - 710 wei
      args caller, stor20[caller] + preIcoTokenHolders[caller]
  require ext_call.success

def sellTokens() payable: 
  require ext_code.size(whitelistAddress)
  call whitelistAddress.isWhitelisted(address _user) with:
       gas gas_remaining - 710 wei
      args caller
  require ext_call.success
  require ext_call.return_data[0]
  require not paused
  require caller
  require call.value >= stor3
  if block.timestamp <= preIcoStartTime:
      if not stor9:
          if block.timestamp > preIcoStartTime:
              if block.timestamp > preIcoFinishTime:
                  require stor9
                  require not stor29
                  if block.timestamp <= preIcoFinishTime:
                      require hardCapPreIco <= hardCapIco
                      require icoSoldTokens <= hardCapIco - hardCapPreIco
                      require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                  else:
                      require icoSoldTokens <= hardCapIco
                      require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                      require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                  if block.timestamp > preIcoStartTime:
                      require call.value + stor12[caller] >= stor12[caller]
                  else:
                      require call.value + icoInvestors[caller] >= icoInvestors[caller]
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              require preIcoSoldTokens <= hardCapPreIco
              if hardCapPreIco - preIcoSoldTokens > 0:
                  if block.timestamp > preIcoStartTime:
                      require call.value + stor12[caller] >= stor12[caller]
                      if call.value + stor12[caller] > maxInvestments:
                          require stor12[caller] <= maxInvestments
                          require maxInvestments - stor12[caller] <= call.value
                          require call.value - maxInvestments + stor12[caller] >= 0
                      else:
                          if block.timestamp > preIcoStartTime:
                              if call.value:
                                  require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                                  if block.timestamp <= preIcoStartTime:
                              else:
                                  if block.timestamp <= preIcoStartTime:
                                      if not stor29:
                          else:
                              if call.value:
                                  require exchangeRateIco * call.value / call.value == exchangeRateIco
                                  if block.timestamp <= preIcoStartTime:
                              else:
                                  if block.timestamp <= preIcoStartTime:
                                      if not stor29:
                  else:
                      require call.value + icoInvestors[caller] >= icoInvestors[caller]
                      if call.value + icoInvestors[caller] > maxInvestments:
                          require icoInvestors[caller] <= maxInvestments
                          require maxInvestments - icoInvestors[caller] <= call.value
                          require call.value - maxInvestments + icoInvestors[caller] >= 0
                      else:
                          if block.timestamp > preIcoStartTime:
                              if call.value:
                                  require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                                  if block.timestamp <= preIcoStartTime:
                              else:
                                  if block.timestamp <= preIcoStartTime:
                                      if not stor29:
                          else:
                              if call.value:
                                  require exchangeRateIco * call.value / call.value == exchangeRateIco
                                  if block.timestamp <= preIcoStartTime:
                              else:
                                  if block.timestamp <= preIcoStartTime:
                                      if not stor29:
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              require stor9
              require not stor29
              if block.timestamp <= preIcoFinishTime:
                  if hardCapPreIco <= hardCapIco:
                      if icoSoldTokens <= hardCapIco - hardCapPreIco:
                          require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          if block.timestamp > preIcoStartTime:
                              if call.value + stor12[caller] >= stor12[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              else:
                  if icoSoldTokens <= hardCapIco:
                      if preIcoSoldTokens <= hardCapIco - icoSoldTokens:
                          require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                          if block.timestamp > preIcoStartTime:
                              if call.value + stor12[caller] >= stor12[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              revert
          require stor9
          if block.timestamp > preIcoStartTime:
              if block.timestamp > preIcoFinishTime:
                  require stor9
                  require not stor29
                  if block.timestamp > preIcoFinishTime:
                      require icoSoldTokens <= hardCapIco
                      require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                      require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      if block.timestamp > preIcoStartTime:
                          if call.value + stor12[caller] >= stor12[caller]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  require hardCapPreIco <= hardCapIco
                  require icoSoldTokens <= hardCapIco - hardCapPreIco
                  require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                  if block.timestamp > preIcoStartTime:
                      require call.value + stor12[caller] >= stor12[caller]
                  else:
                      require call.value + icoInvestors[caller] >= icoInvestors[caller]
              else:
                  require preIcoSoldTokens <= hardCapPreIco
                  if hardCapPreIco - preIcoSoldTokens > 0:
                      if block.timestamp > preIcoStartTime:
                          require call.value + stor12[caller] >= stor12[caller]
                          if call.value + stor12[caller] > maxInvestments:
                              require stor12[caller] <= maxInvestments
                              require maxInvestments - stor12[caller] <= call.value
                              require call.value - maxInvestments + stor12[caller] >= 0
                          else:
                              if block.timestamp > preIcoStartTime:
                                  if call.value:
                                      require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                              else:
                                  if call.value:
                                      require exchangeRateIco * call.value / call.value == exchangeRateIco
                              if block.timestamp <= preIcoStartTime:
                      else:
                          require call.value + icoInvestors[caller] >= icoInvestors[caller]
                          if call.value + icoInvestors[caller] > maxInvestments:
                              require icoInvestors[caller] <= maxInvestments
                              require maxInvestments - icoInvestors[caller] <= call.value
                              require call.value - maxInvestments + icoInvestors[caller] >= 0
                          else:
                              if block.timestamp > preIcoStartTime:
                                  if call.value:
                                      require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                              else:
                                  if call.value:
                                      require exchangeRateIco * call.value / call.value == exchangeRateIco
                              if block.timestamp <= preIcoStartTime:
                  else:
                      require stor9
                      require not stor29
                      if block.timestamp <= preIcoFinishTime:
                          require hardCapPreIco <= hardCapIco
                          require icoSoldTokens <= hardCapIco - hardCapPreIco
                          require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          if block.timestamp > preIcoStartTime:
                              if call.value + stor12[caller] >= stor12[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require icoSoldTokens <= hardCapIco
                      require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                      require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      if block.timestamp <= preIcoStartTime:
          else:
              require stor9
              require not stor29
              if block.timestamp > preIcoFinishTime:
                  require icoSoldTokens <= hardCapIco
                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                  require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                  if block.timestamp > preIcoStartTime:
                      if call.value + stor12[caller] >= stor12[caller]:
                          if call.value + stor12[caller] <= maxInvestments:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if stor12[caller] <= maxInvestments:
                              if maxInvestments - stor12[caller] <= call.value:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  else:
                      if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                          if call.value + icoInvestors[caller] <= maxInvestments:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if icoInvestors[caller] <= maxInvestments:
                              if maxInvestments - icoInvestors[caller] <= call.value:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  revert
              require hardCapPreIco <= hardCapIco
              require icoSoldTokens <= hardCapIco - hardCapPreIco
              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
              if block.timestamp > preIcoStartTime:
                  require call.value + stor12[caller] >= stor12[caller]
                  if call.value + stor12[caller] > maxInvestments:
                      require stor12[caller] <= maxInvestments
                      require maxInvestments - stor12[caller] <= call.value
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              else:
                  require call.value + icoInvestors[caller] >= icoInvestors[caller]
                  if call.value + icoInvestors[caller] > maxInvestments:
                      require icoInvestors[caller] <= maxInvestments
                      require maxInvestments - icoInvestors[caller] <= call.value
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              if call.value:
              if block.timestamp > preIcoStartTime:
              else:
      else:
          if block.timestamp <= icoStartTime:
              if block.timestamp > preIcoStartTime:
                  if block.timestamp > preIcoFinishTime:
                      require block.timestamp > icoStartTime
                      require not stor29
                      if block.timestamp > preIcoFinishTime:
                          require icoSoldTokens <= hardCapIco
                          require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                          require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                          if block.timestamp > preIcoStartTime:
                              if call.value + stor12[caller] >= stor12[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require hardCapPreIco <= hardCapIco
                      require icoSoldTokens <= hardCapIco - hardCapPreIco
                      require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                      if block.timestamp > preIcoStartTime:
                          require call.value + stor12[caller] >= stor12[caller]
                      else:
                          require call.value + icoInvestors[caller] >= icoInvestors[caller]
                  else:
                      require preIcoSoldTokens <= hardCapPreIco
                      if hardCapPreIco - preIcoSoldTokens > 0:
                          if block.timestamp > preIcoStartTime:
                              require call.value + stor12[caller] >= stor12[caller]
                              if call.value + stor12[caller] > maxInvestments:
                                  require stor12[caller] <= maxInvestments
                                  require maxInvestments - stor12[caller] <= call.value
                                  require call.value - maxInvestments + stor12[caller] >= 0
                              else:
                                  if block.timestamp > preIcoStartTime:
                                      if call.value:
                                          require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                                  else:
                                      if call.value:
                                          require exchangeRateIco * call.value / call.value == exchangeRateIco
                                  if block.timestamp <= preIcoStartTime:
                          else:
                              require call.value + icoInvestors[caller] >= icoInvestors[caller]
                              if call.value + icoInvestors[caller] > maxInvestments:
                                  require icoInvestors[caller] <= maxInvestments
                                  require maxInvestments - icoInvestors[caller] <= call.value
                                  require call.value - maxInvestments + icoInvestors[caller] >= 0
                              else:
                                  if block.timestamp > preIcoStartTime:
                                      if call.value:
                                          require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                                  else:
                                      if call.value:
                                          require exchangeRateIco * call.value / call.value == exchangeRateIco
                                  if block.timestamp <= preIcoStartTime:
                      else:
                          require block.timestamp > icoStartTime
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                              if block.timestamp > preIcoStartTime:
                                  if call.value + stor12[caller] >= stor12[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                          require icoSoldTokens <= hardCapIco
                          require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                          require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                          if block.timestamp <= preIcoStartTime:
              else:
                  require block.timestamp > icoStartTime
                  if block.timestamp <= preIcoStartTime:
                      require block.timestamp > icoStartTime
                      require not stor29
                      if block.timestamp <= preIcoFinishTime:
                          require hardCapPreIco <= hardCapIco
                          require icoSoldTokens <= hardCapIco - hardCapPreIco
                          require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          if block.timestamp > preIcoStartTime:
                              if call.value + stor12[caller] >= stor12[caller]:
                                  if call.value + stor12[caller] <= maxInvestments:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if stor12[caller] <= maxInvestments:
                                      if maxInvestments - stor12[caller] <= call.value:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                  if call.value + icoInvestors[caller] <= maxInvestments:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if icoInvestors[caller] <= maxInvestments:
                                      if maxInvestments - icoInvestors[caller] <= call.value:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require icoSoldTokens <= hardCapIco
                      require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                      require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      if block.timestamp > preIcoStartTime:
                          require call.value + stor12[caller] >= stor12[caller]
                          if call.value + stor12[caller] > maxInvestments:
                              require stor12[caller] <= maxInvestments
                      else:
                          require call.value + icoInvestors[caller] >= icoInvestors[caller]
                          if call.value + icoInvestors[caller] > maxInvestments:
                              require icoInvestors[caller] <= maxInvestments
                  else:
                      if block.timestamp > preIcoFinishTime:
                          require block.timestamp > icoStartTime
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              if hardCapPreIco <= hardCapIco:
                                  if icoSoldTokens <= hardCapIco - hardCapPreIco:
                                      require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                                      if block.timestamp > preIcoStartTime:
                                          if call.value + stor12[caller] >= stor12[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if icoSoldTokens <= hardCapIco:
                                  if preIcoSoldTokens <= hardCapIco - icoSoldTokens:
                                      require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                                      if block.timestamp > preIcoStartTime:
                                          if call.value + stor12[caller] >= stor12[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require preIcoSoldTokens <= hardCapPreIco
                      if hardCapPreIco - preIcoSoldTokens > 0:
                          if block.timestamp > preIcoStartTime:
                              require call.value + stor12[caller] >= stor12[caller]
                              if call.value + stor12[caller] > maxInvestments:
                                  require stor12[caller] <= maxInvestments
                                  require maxInvestments - stor12[caller] <= call.value
                                  require call.value - maxInvestments + stor12[caller] >= 0
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              require call.value + icoInvestors[caller] >= icoInvestors[caller]
                              if call.value + icoInvestors[caller] > maxInvestments:
                                  require icoInvestors[caller] <= maxInvestments
                                  require maxInvestments - icoInvestors[caller] <= call.value
                                  require call.value - maxInvestments + icoInvestors[caller] >= 0
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if block.timestamp > preIcoStartTime:
                              if call.value:
                                  require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                              else:
                                  if block.timestamp <= preIcoStartTime:
                          else:
                              if call.value:
                                  require exchangeRateIco * call.value / call.value == exchangeRateIco
                              else:
                                  if block.timestamp <= preIcoStartTime:
                      else:
                          require block.timestamp > icoStartTime
                          require not stor29
                          if block.timestamp > preIcoFinishTime:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                          else:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                              if block.timestamp <= preIcoStartTime:
          else:
              if block.timestamp > preIcoStartTime:
                  if block.timestamp > preIcoFinishTime:
                      require block.timestamp < stor8
                      require not stor29
                      if block.timestamp <= preIcoFinishTime:
                          if hardCapPreIco <= hardCapIco:
                              if icoSoldTokens <= hardCapIco - hardCapPreIco:
                                  require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                                  if block.timestamp > preIcoStartTime:
                                      if call.value + stor12[caller] >= stor12[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if icoSoldTokens <= hardCapIco:
                              if preIcoSoldTokens <= hardCapIco - icoSoldTokens:
                                  require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                                  if block.timestamp > preIcoStartTime:
                                      if call.value + stor12[caller] >= stor12[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  require preIcoSoldTokens <= hardCapPreIco
                  if hardCapPreIco - preIcoSoldTokens > 0:
                      if block.timestamp > preIcoStartTime:
                          require call.value + stor12[caller] >= stor12[caller]
                          if call.value + stor12[caller] > maxInvestments:
                              require stor12[caller] <= maxInvestments
                              require maxInvestments - stor12[caller] <= call.value
                              require call.value - maxInvestments + stor12[caller] >= 0
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          require call.value + icoInvestors[caller] >= icoInvestors[caller]
                          if call.value + icoInvestors[caller] > maxInvestments:
                              require icoInvestors[caller] <= maxInvestments
                              require maxInvestments - icoInvestors[caller] <= call.value
                              require call.value - maxInvestments + icoInvestors[caller] >= 0
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if block.timestamp > preIcoStartTime:
                          if call.value:
                              require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                          else:
                              if block.timestamp <= preIcoStartTime:
                      else:
                          if call.value:
                              require exchangeRateIco * call.value / call.value == exchangeRateIco
                          else:
                              if block.timestamp <= preIcoStartTime:
                  else:
                      require block.timestamp < stor8
                      require not stor29
                      if block.timestamp > preIcoFinishTime:
                          require icoSoldTokens <= hardCapIco
                          require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                          require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require hardCapPreIco <= hardCapIco
                          require icoSoldTokens <= hardCapIco - hardCapPreIco
                          require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          if block.timestamp <= preIcoStartTime:
              else:
                  require block.timestamp < stor8
                  if block.timestamp > preIcoStartTime:
                      if block.timestamp > preIcoFinishTime:
                          require block.timestamp < stor8
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                              if block.timestamp > preIcoStartTime:
                                  if call.value + stor12[caller] >= stor12[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                          require icoSoldTokens <= hardCapIco
                          require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                          require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                          if block.timestamp <= preIcoStartTime:
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp > preIcoStartTime:
                                  require call.value + stor12[caller] >= stor12[caller]
                                  if call.value + stor12[caller] > maxInvestments:
                                      require stor12[caller] <= maxInvestments
                                      require maxInvestments - stor12[caller] <= call.value
                                      require call.value - maxInvestments + stor12[caller] >= 0
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  require call.value + icoInvestors[caller] >= icoInvestors[caller]
                                  if call.value + icoInvestors[caller] > maxInvestments:
                                      require icoInvestors[caller] <= maxInvestments
                                      require maxInvestments - icoInvestors[caller] <= call.value
                                      require call.value - maxInvestments + icoInvestors[caller] >= 0
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp > preIcoStartTime:
                                  if call.value:
                                      require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                                  else:
                                      if block.timestamp <= preIcoStartTime:
                              else:
                                  if call.value:
                                      require exchangeRateIco * call.value / call.value == exchangeRateIco
                                  else:
                                      if block.timestamp <= preIcoStartTime:
                          else:
                              require block.timestamp < stor8
                              require not stor29
                              if block.timestamp <= preIcoFinishTime:
                                  require hardCapPreIco <= hardCapIco
                                  require icoSoldTokens <= hardCapIco - hardCapPreIco
                                  require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                              else:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                                  require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                  else:
                      require block.timestamp < stor8
                      require not stor29
                      if block.timestamp > preIcoFinishTime:
                          require icoSoldTokens <= hardCapIco
                          require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                          require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                          if block.timestamp > preIcoStartTime:
                              if call.value + stor12[caller] >= stor12[caller]:
                                  if call.value + stor12[caller] <= maxInvestments:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if stor12[caller] <= maxInvestments:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                  if call.value + icoInvestors[caller] <= maxInvestments:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if icoInvestors[caller] <= maxInvestments:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require hardCapPreIco <= hardCapIco
                      require icoSoldTokens <= hardCapIco - hardCapPreIco
                      require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                      if block.timestamp > preIcoStartTime:
                          require call.value + stor12[caller] >= stor12[caller]
                          if call.value + stor12[caller] > maxInvestments:
                              require stor12[caller] <= maxInvestments
                      else:
                          require call.value + icoInvestors[caller] >= icoInvestors[caller]
                          if call.value + icoInvestors[caller] > maxInvestments:
                              require icoInvestors[caller] <= maxInvestments
  else:
      if not stor9:
          if block.timestamp < preIcoFinishTime:
              if block.timestamp > preIcoFinishTime:
                  require stor9
                  require not stor29
                  if block.timestamp <= preIcoFinishTime:
                      require hardCapPreIco <= hardCapIco
                      require icoSoldTokens <= hardCapIco - hardCapPreIco
                      require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                  else:
                      require icoSoldTokens <= hardCapIco
                      require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                      require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                  if block.timestamp < preIcoFinishTime:
                      require call.value + stor12[caller] >= stor12[caller]
                  else:
                      require call.value + icoInvestors[caller] >= icoInvestors[caller]
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              require preIcoSoldTokens <= hardCapPreIco
              if hardCapPreIco - preIcoSoldTokens > 0:
                  if block.timestamp < preIcoFinishTime:
                      require call.value + stor12[caller] >= stor12[caller]
                      if call.value + stor12[caller] > maxInvestments:
                          require stor12[caller] <= maxInvestments
                          require maxInvestments - stor12[caller] <= call.value
                          require call.value - maxInvestments + stor12[caller] >= 0
                      else:
                          if block.timestamp < preIcoFinishTime:
                              if call.value:
                                  require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                                  if block.timestamp >= preIcoFinishTime:
                              else:
                                  if block.timestamp >= preIcoFinishTime:
                                      if not stor29:
                          else:
                              if call.value:
                                  require exchangeRateIco * call.value / call.value == exchangeRateIco
                                  if block.timestamp >= preIcoFinishTime:
                              else:
                                  if block.timestamp >= preIcoFinishTime:
                                      if not stor29:
                  else:
                      require call.value + icoInvestors[caller] >= icoInvestors[caller]
                      if call.value + icoInvestors[caller] > maxInvestments:
                          require icoInvestors[caller] <= maxInvestments
                          require maxInvestments - icoInvestors[caller] <= call.value
                          require call.value - maxInvestments + icoInvestors[caller] >= 0
                      else:
                          if block.timestamp < preIcoFinishTime:
                              if call.value:
                                  require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                                  if block.timestamp >= preIcoFinishTime:
                              else:
                                  if block.timestamp >= preIcoFinishTime:
                                      if not stor29:
                          else:
                              if call.value:
                                  require exchangeRateIco * call.value / call.value == exchangeRateIco
                                  if block.timestamp >= preIcoFinishTime:
                              else:
                                  if block.timestamp >= preIcoFinishTime:
                                      if not stor29:
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              require stor9
              require not stor29
              if block.timestamp <= preIcoFinishTime:
                  if hardCapPreIco <= hardCapIco:
                      if icoSoldTokens <= hardCapIco - hardCapPreIco:
                          require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          if block.timestamp < preIcoFinishTime:
                              if call.value + stor12[caller] >= stor12[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              else:
                  if icoSoldTokens <= hardCapIco:
                      if preIcoSoldTokens <= hardCapIco - icoSoldTokens:
                          require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                          if block.timestamp < preIcoFinishTime:
                              if call.value + stor12[caller] >= stor12[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              revert
          require stor9
          if block.timestamp < preIcoFinishTime:
              if block.timestamp > preIcoFinishTime:
                  require stor9
                  require not stor29
                  if block.timestamp > preIcoFinishTime:
                      require icoSoldTokens <= hardCapIco
                      require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                      require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      if block.timestamp < preIcoFinishTime:
                          if call.value + stor12[caller] >= stor12[caller]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  require hardCapPreIco <= hardCapIco
                  require icoSoldTokens <= hardCapIco - hardCapPreIco
                  require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                  if block.timestamp < preIcoFinishTime:
                      require call.value + stor12[caller] >= stor12[caller]
                  else:
                      require call.value + icoInvestors[caller] >= icoInvestors[caller]
              else:
                  require preIcoSoldTokens <= hardCapPreIco
                  if hardCapPreIco - preIcoSoldTokens > 0:
                      if block.timestamp < preIcoFinishTime:
                          require call.value + stor12[caller] >= stor12[caller]
                          if call.value + stor12[caller] > maxInvestments:
                              require stor12[caller] <= maxInvestments
                              require maxInvestments - stor12[caller] <= call.value
                              require call.value - maxInvestments + stor12[caller] >= 0
                          else:
                              if block.timestamp < preIcoFinishTime:
                                  if call.value:
                                      require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                              else:
                                  if call.value:
                                      require exchangeRateIco * call.value / call.value == exchangeRateIco
                              if block.timestamp >= preIcoFinishTime:
                      else:
                          require call.value + icoInvestors[caller] >= icoInvestors[caller]
                          if call.value + icoInvestors[caller] > maxInvestments:
                              require icoInvestors[caller] <= maxInvestments
                              require maxInvestments - icoInvestors[caller] <= call.value
                              require call.value - maxInvestments + icoInvestors[caller] >= 0
                          else:
                              if block.timestamp < preIcoFinishTime:
                                  if call.value:
                                      require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                              else:
                                  if call.value:
                                      require exchangeRateIco * call.value / call.value == exchangeRateIco
                              if block.timestamp >= preIcoFinishTime:
                  else:
                      require stor9
                      require not stor29
                      if block.timestamp <= preIcoFinishTime:
                          require hardCapPreIco <= hardCapIco
                          require icoSoldTokens <= hardCapIco - hardCapPreIco
                          require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          if block.timestamp < preIcoFinishTime:
                              if call.value + stor12[caller] >= stor12[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require icoSoldTokens <= hardCapIco
                      require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                      require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      if block.timestamp >= preIcoFinishTime:
          else:
              require stor9
              require not stor29
              if block.timestamp > preIcoFinishTime:
                  require icoSoldTokens <= hardCapIco
                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                  require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                  if block.timestamp < preIcoFinishTime:
                      if call.value + stor12[caller] >= stor12[caller]:
                          if call.value + stor12[caller] <= maxInvestments:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if stor12[caller] <= maxInvestments:
                              if maxInvestments - stor12[caller] <= call.value:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  else:
                      if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                          if call.value + icoInvestors[caller] <= maxInvestments:
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if icoInvestors[caller] <= maxInvestments:
                              if maxInvestments - icoInvestors[caller] <= call.value:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  revert
              require hardCapPreIco <= hardCapIco
              require icoSoldTokens <= hardCapIco - hardCapPreIco
              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
              if block.timestamp < preIcoFinishTime:
                  require call.value + stor12[caller] >= stor12[caller]
                  if call.value + stor12[caller] > maxInvestments:
                      require stor12[caller] <= maxInvestments
                      require maxInvestments - stor12[caller] <= call.value
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              else:
                  require call.value + icoInvestors[caller] >= icoInvestors[caller]
                  if call.value + icoInvestors[caller] > maxInvestments:
                      require icoInvestors[caller] <= maxInvestments
                      require maxInvestments - icoInvestors[caller] <= call.value
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              if call.value:
              if block.timestamp < preIcoFinishTime:
              else:
      else:
          if block.timestamp <= icoStartTime:
              if block.timestamp < preIcoFinishTime:
                  if block.timestamp > preIcoFinishTime:
                      require block.timestamp > icoStartTime
                      require not stor29
                      if block.timestamp > preIcoFinishTime:
                          require icoSoldTokens <= hardCapIco
                          require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                          require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                          if block.timestamp < preIcoFinishTime:
                              if call.value + stor12[caller] >= stor12[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require hardCapPreIco <= hardCapIco
                      require icoSoldTokens <= hardCapIco - hardCapPreIco
                      require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                      if block.timestamp < preIcoFinishTime:
                          require call.value + stor12[caller] >= stor12[caller]
                      else:
                          require call.value + icoInvestors[caller] >= icoInvestors[caller]
                  else:
                      require preIcoSoldTokens <= hardCapPreIco
                      if hardCapPreIco - preIcoSoldTokens > 0:
                          if block.timestamp < preIcoFinishTime:
                              require call.value + stor12[caller] >= stor12[caller]
                              if call.value + stor12[caller] > maxInvestments:
                                  require stor12[caller] <= maxInvestments
                                  require maxInvestments - stor12[caller] <= call.value
                                  require call.value - maxInvestments + stor12[caller] >= 0
                              else:
                                  if block.timestamp < preIcoFinishTime:
                                      if call.value:
                                          require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                                  else:
                                      if call.value:
                                          require exchangeRateIco * call.value / call.value == exchangeRateIco
                                  if block.timestamp >= preIcoFinishTime:
                          else:
                              require call.value + icoInvestors[caller] >= icoInvestors[caller]
                              if call.value + icoInvestors[caller] > maxInvestments:
                                  require icoInvestors[caller] <= maxInvestments
                                  require maxInvestments - icoInvestors[caller] <= call.value
                                  require call.value - maxInvestments + icoInvestors[caller] >= 0
                              else:
                                  if block.timestamp < preIcoFinishTime:
                                      if call.value:
                                          require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                                  else:
                                      if call.value:
                                          require exchangeRateIco * call.value / call.value == exchangeRateIco
                                  if block.timestamp >= preIcoFinishTime:
                      else:
                          require block.timestamp > icoStartTime
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                              if block.timestamp < preIcoFinishTime:
                                  if call.value + stor12[caller] >= stor12[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                          require icoSoldTokens <= hardCapIco
                          require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                          require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                          if block.timestamp >= preIcoFinishTime:
              else:
                  require block.timestamp > icoStartTime
                  if block.timestamp >= preIcoFinishTime:
                      require block.timestamp > icoStartTime
                      require not stor29
                      if block.timestamp <= preIcoFinishTime:
                          require hardCapPreIco <= hardCapIco
                          require icoSoldTokens <= hardCapIco - hardCapPreIco
                          require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          if block.timestamp < preIcoFinishTime:
                              if call.value + stor12[caller] >= stor12[caller]:
                                  if call.value + stor12[caller] <= maxInvestments:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if stor12[caller] <= maxInvestments:
                                      if maxInvestments - stor12[caller] <= call.value:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                  if call.value + icoInvestors[caller] <= maxInvestments:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if icoInvestors[caller] <= maxInvestments:
                                      if maxInvestments - icoInvestors[caller] <= call.value:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require icoSoldTokens <= hardCapIco
                      require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                      require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      if block.timestamp < preIcoFinishTime:
                          require call.value + stor12[caller] >= stor12[caller]
                          if call.value + stor12[caller] > maxInvestments:
                              require stor12[caller] <= maxInvestments
                      else:
                          require call.value + icoInvestors[caller] >= icoInvestors[caller]
                          if call.value + icoInvestors[caller] > maxInvestments:
                              require icoInvestors[caller] <= maxInvestments
                  else:
                      if block.timestamp > preIcoFinishTime:
                          require block.timestamp > icoStartTime
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              if hardCapPreIco <= hardCapIco:
                                  if icoSoldTokens <= hardCapIco - hardCapPreIco:
                                      require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                                      if block.timestamp < preIcoFinishTime:
                                          if call.value + stor12[caller] >= stor12[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if icoSoldTokens <= hardCapIco:
                                  if preIcoSoldTokens <= hardCapIco - icoSoldTokens:
                                      require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                                      if block.timestamp < preIcoFinishTime:
                                          if call.value + stor12[caller] >= stor12[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require preIcoSoldTokens <= hardCapPreIco
                      if hardCapPreIco - preIcoSoldTokens > 0:
                          if block.timestamp < preIcoFinishTime:
                              require call.value + stor12[caller] >= stor12[caller]
                              if call.value + stor12[caller] > maxInvestments:
                                  require stor12[caller] <= maxInvestments
                                  require maxInvestments - stor12[caller] <= call.value
                                  require call.value - maxInvestments + stor12[caller] >= 0
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              require call.value + icoInvestors[caller] >= icoInvestors[caller]
                              if call.value + icoInvestors[caller] > maxInvestments:
                                  require icoInvestors[caller] <= maxInvestments
                                  require maxInvestments - icoInvestors[caller] <= call.value
                                  require call.value - maxInvestments + icoInvestors[caller] >= 0
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if block.timestamp < preIcoFinishTime:
                              if call.value:
                                  require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                              else:
                                  if block.timestamp >= preIcoFinishTime:
                          else:
                              if call.value:
                                  require exchangeRateIco * call.value / call.value == exchangeRateIco
                              else:
                                  if block.timestamp >= preIcoFinishTime:
                      else:
                          require block.timestamp > icoStartTime
                          require not stor29
                          if block.timestamp > preIcoFinishTime:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                          else:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                              if block.timestamp >= preIcoFinishTime:
          else:
              if block.timestamp < preIcoFinishTime:
                  if block.timestamp > preIcoFinishTime:
                      require block.timestamp < stor8
                      require not stor29
                      if block.timestamp <= preIcoFinishTime:
                          if hardCapPreIco <= hardCapIco:
                              if icoSoldTokens <= hardCapIco - hardCapPreIco:
                                  require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                                  if block.timestamp < preIcoFinishTime:
                                      if call.value + stor12[caller] >= stor12[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          if icoSoldTokens <= hardCapIco:
                              if preIcoSoldTokens <= hardCapIco - icoSoldTokens:
                                  require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                                  if block.timestamp < preIcoFinishTime:
                                      if call.value + stor12[caller] >= stor12[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      revert
                  require preIcoSoldTokens <= hardCapPreIco
                  if hardCapPreIco - preIcoSoldTokens > 0:
                      if block.timestamp < preIcoFinishTime:
                          require call.value + stor12[caller] >= stor12[caller]
                          if call.value + stor12[caller] > maxInvestments:
                              require stor12[caller] <= maxInvestments
                              require maxInvestments - stor12[caller] <= call.value
                              require call.value - maxInvestments + stor12[caller] >= 0
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          require call.value + icoInvestors[caller] >= icoInvestors[caller]
                          if call.value + icoInvestors[caller] > maxInvestments:
                              require icoInvestors[caller] <= maxInvestments
                              require maxInvestments - icoInvestors[caller] <= call.value
                              require call.value - maxInvestments + icoInvestors[caller] >= 0
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if block.timestamp < preIcoFinishTime:
                          if call.value:
                              require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                          else:
                              if block.timestamp >= preIcoFinishTime:
                      else:
                          if call.value:
                              require exchangeRateIco * call.value / call.value == exchangeRateIco
                          else:
                              if block.timestamp >= preIcoFinishTime:
                  else:
                      require block.timestamp < stor8
                      require not stor29
                      if block.timestamp > preIcoFinishTime:
                          require icoSoldTokens <= hardCapIco
                          require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                          require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require hardCapPreIco <= hardCapIco
                          require icoSoldTokens <= hardCapIco - hardCapPreIco
                          require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          if block.timestamp >= preIcoFinishTime:
              else:
                  require block.timestamp < stor8
                  if block.timestamp < preIcoFinishTime:
                      if block.timestamp > preIcoFinishTime:
                          require block.timestamp < stor8
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                              if block.timestamp < preIcoFinishTime:
                                  if call.value + stor12[caller] >= stor12[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                          require icoSoldTokens <= hardCapIco
                          require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                          require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                          if block.timestamp >= preIcoFinishTime:
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp < preIcoFinishTime:
                                  require call.value + stor12[caller] >= stor12[caller]
                                  if call.value + stor12[caller] > maxInvestments:
                                      require stor12[caller] <= maxInvestments
                                      require maxInvestments - stor12[caller] <= call.value
                                      require call.value - maxInvestments + stor12[caller] >= 0
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  require call.value + icoInvestors[caller] >= icoInvestors[caller]
                                  if call.value + icoInvestors[caller] > maxInvestments:
                                      require icoInvestors[caller] <= maxInvestments
                                      require maxInvestments - icoInvestors[caller] <= call.value
                                      require call.value - maxInvestments + icoInvestors[caller] >= 0
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if block.timestamp < preIcoFinishTime:
                                  if call.value:
                                      require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                                  else:
                                      if block.timestamp >= preIcoFinishTime:
                              else:
                                  if call.value:
                                      require exchangeRateIco * call.value / call.value == exchangeRateIco
                                  else:
                                      if block.timestamp >= preIcoFinishTime:
                          else:
                              require block.timestamp < stor8
                              require not stor29
                              if block.timestamp <= preIcoFinishTime:
                                  require hardCapPreIco <= hardCapIco
                                  require icoSoldTokens <= hardCapIco - hardCapPreIco
                                  require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                              else:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                                  require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                  else:
                      require block.timestamp < stor8
                      require not stor29
                      if block.timestamp > preIcoFinishTime:
                          require icoSoldTokens <= hardCapIco
                          require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                          require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                          if block.timestamp < preIcoFinishTime:
                              if call.value + stor12[caller] >= stor12[caller]:
                                  if call.value + stor12[caller] <= maxInvestments:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if stor12[caller] <= maxInvestments:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                  if call.value + icoInvestors[caller] <= maxInvestments:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if icoInvestors[caller] <= maxInvestments:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require hardCapPreIco <= hardCapIco
                      require icoSoldTokens <= hardCapIco - hardCapPreIco
                      require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                      if block.timestamp < preIcoFinishTime:
                          require call.value + stor12[caller] >= stor12[caller]
                          if call.value + stor12[caller] > maxInvestments:
                              require stor12[caller] <= maxInvestments
                      else:
                          require call.value + icoInvestors[caller] >= icoInvestors[caller]
                          if call.value + icoInvestors[caller] > maxInvestments:
                              require icoInvestors[caller] <= maxInvestments
  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)

def _fallback(?) payable: # default function
  if calldata.size < 4:
      require ext_code.size(whitelistAddress)
      call whitelistAddress.isWhitelisted(address _user) with:
           gas gas_remaining - 710 wei
          args caller
      require ext_call.success
      require ext_call.return_data[0]
      require not paused
      require caller
      require call.value >= stor3
      if block.timestamp <= preIcoStartTime:
          if not stor9:
              if block.timestamp > preIcoStartTime:
                  if block.timestamp > preIcoFinishTime:
                      require stor9
                      require not stor29
                      if block.timestamp > preIcoFinishTime:
                          require icoSoldTokens <= hardCapIco
                          require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                          require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require hardCapPreIco <= hardCapIco
                          require icoSoldTokens <= hardCapIco - hardCapPreIco
                          require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          if block.timestamp <= preIcoStartTime:
                  else:
                      require preIcoSoldTokens <= hardCapPreIco
                      if hardCapPreIco - preIcoSoldTokens > 0:
                          if block.timestamp > preIcoStartTime:
                              if call.value + stor12[caller] >= stor12[caller]:
                                  if call.value + stor12[caller] <= maxInvestments:
                                      if block.timestamp > preIcoStartTime:
                                          if call.value:
                                              require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if call.value:
                                              require exchangeRateIco * call.value / call.value == exchangeRateIco
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      ('iszero', 'callvalue')
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if stor12[caller] <= maxInvestments:
                                      if maxInvestments - stor12[caller] <= call.value:
                                          if call.value - maxInvestments + stor12[caller] >= 0:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                  if call.value + icoInvestors[caller] <= maxInvestments:
                                      if block.timestamp > preIcoStartTime:
                                          if call.value:
                                              require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if call.value:
                                              require exchangeRateIco * call.value / call.value == exchangeRateIco
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      ('iszero', 'callvalue')
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if icoInvestors[caller] <= maxInvestments:
                                      if maxInvestments - icoInvestors[caller] <= call.value:
                                          if call.value - maxInvestments + icoInvestors[caller] >= 0:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require stor9
                      require not stor29
                      if block.timestamp <= preIcoFinishTime:
                          require hardCapPreIco <= hardCapIco
                          require icoSoldTokens <= hardCapIco - hardCapPreIco
                          require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                      else:
                          require icoSoldTokens <= hardCapIco
                          require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                          require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
              else:
                  require stor9
                  if block.timestamp <= preIcoStartTime:
                      require stor9
                      require not stor29
                      if block.timestamp <= preIcoFinishTime:
                          require hardCapPreIco <= hardCapIco
                          require icoSoldTokens <= hardCapIco - hardCapPreIco
                          require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          if block.timestamp > preIcoStartTime:
                              if call.value + stor12[caller] >= stor12[caller]:
                                  if call.value + stor12[caller] <= maxInvestments:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if stor12[caller] <= maxInvestments:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                  if call.value + icoInvestors[caller] <= maxInvestments:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if icoInvestors[caller] <= maxInvestments:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require icoSoldTokens <= hardCapIco
                      require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                      require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      if block.timestamp > preIcoStartTime:
                          require call.value + stor12[caller] >= stor12[caller]
                          if call.value + stor12[caller] > maxInvestments:
                      else:
                          require call.value + icoInvestors[caller] >= icoInvestors[caller]
                          if call.value + icoInvestors[caller] > maxInvestments:
                  else:
                      if block.timestamp > preIcoFinishTime:
                          require stor9
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp > preIcoStartTime:
                                  require call.value + stor12[caller] >= stor12[caller]
                                  if call.value + stor12[caller] <= maxInvestments:
                                      if block.timestamp > preIcoStartTime:
                                          if call.value:
                                              require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if call.value:
                                              require exchangeRateIco * call.value / call.value == exchangeRateIco
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      ('iszero', 'callvalue')
                                  else:
                                      require stor12[caller] <= maxInvestments
                                      require maxInvestments - stor12[caller] <= call.value
                              else:
                                  require call.value + icoInvestors[caller] >= icoInvestors[caller]
                                  if call.value + icoInvestors[caller] <= maxInvestments:
                                      if block.timestamp > preIcoStartTime:
                                          if call.value:
                                              require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if call.value:
                                              require exchangeRateIco * call.value / call.value == exchangeRateIco
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      ('iszero', 'callvalue')
                                  else:
                                      require icoInvestors[caller] <= maxInvestments
                                      require maxInvestments - icoInvestors[caller] <= call.value
                          else:
                              require stor9
                              require not stor29
                              if block.timestamp > preIcoFinishTime:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              else:
                                  require hardCapPreIco <= hardCapIco
                                  require icoSoldTokens <= hardCapIco - hardCapPreIco
                                  require hardCapIco - hardCapPreIco - icoSoldTokens > 0
          else:
              if block.timestamp > icoStartTime:
                  if block.timestamp > preIcoStartTime:
                      if block.timestamp > preIcoFinishTime:
                          require block.timestamp < stor8
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp > preIcoStartTime:
                                  require call.value + stor12[caller] >= stor12[caller]
                                  if call.value + stor12[caller] > maxInvestments:
                                      require stor12[caller] <= maxInvestments
                                      require maxInvestments - stor12[caller] <= call.value
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  require call.value + icoInvestors[caller] >= icoInvestors[caller]
                                  if call.value + icoInvestors[caller] > maxInvestments:
                                      require icoInvestors[caller] <= maxInvestments
                                      require maxInvestments - icoInvestors[caller] <= call.value
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if call.value:
                              if block.timestamp > preIcoStartTime:
                              else:
                          else:
                              require block.timestamp < stor8
                              require not stor29
                              if block.timestamp > preIcoFinishTime:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                  else:
                      require block.timestamp < stor8
                      if block.timestamp > preIcoStartTime:
                          if block.timestamp <= preIcoFinishTime:
                              require preIcoSoldTokens <= hardCapPreIco
                              if hardCapPreIco - preIcoSoldTokens > 0:
                                  if block.timestamp > preIcoStartTime:
                                      if call.value + stor12[caller] >= stor12[caller]:
                                          if call.value + stor12[caller] <= maxInvestments:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if stor12[caller] <= maxInvestments:
                                              if maxInvestments - stor12[caller] <= call.value:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                          if call.value + icoInvestors[caller] <= maxInvestments:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if icoInvestors[caller] <= maxInvestments:
                                              if maxInvestments - icoInvestors[caller] <= call.value:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  require block.timestamp < stor8
                                  require not stor29
                                  if block.timestamp <= preIcoFinishTime:
                                      if hardCapPreIco <= hardCapIco:
                                          if icoSoldTokens <= hardCapIco - hardCapPreIco:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if icoSoldTokens <= hardCapIco:
                                          if preIcoSoldTokens <= hardCapIco - icoSoldTokens:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                          require block.timestamp < stor8
                          require not stor29
                          if block.timestamp > preIcoFinishTime:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                          else:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                      else:
                          require block.timestamp < stor8
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                          if block.timestamp > preIcoStartTime:
                              require call.value + stor12[caller] >= stor12[caller]
                          else:
                              require call.value + icoInvestors[caller] >= icoInvestors[caller]
              else:
                  if block.timestamp > preIcoStartTime:
                      if block.timestamp > preIcoFinishTime:
                          require block.timestamp > icoStartTime
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp > preIcoStartTime:
                                  require call.value + stor12[caller] >= stor12[caller]
                                  if call.value + stor12[caller] <= maxInvestments:
                                      if block.timestamp > preIcoStartTime:
                                          if call.value:
                                              require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if call.value:
                                              require exchangeRateIco * call.value / call.value == exchangeRateIco
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      ('iszero', 'callvalue')
                                  else:
                                      require stor12[caller] <= maxInvestments
                                      require maxInvestments - stor12[caller] <= call.value
                              else:
                                  require call.value + icoInvestors[caller] >= icoInvestors[caller]
                                  if call.value + icoInvestors[caller] <= maxInvestments:
                                      if block.timestamp > preIcoStartTime:
                                          if call.value:
                                              require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if call.value:
                                              require exchangeRateIco * call.value / call.value == exchangeRateIco
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      ('iszero', 'callvalue')
                                  else:
                                      require icoInvestors[caller] <= maxInvestments
                                      require maxInvestments - icoInvestors[caller] <= call.value
                          else:
                              require block.timestamp > icoStartTime
                              require not stor29
                              if block.timestamp > preIcoFinishTime:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              else:
                                  require hardCapPreIco <= hardCapIco
                                  require icoSoldTokens <= hardCapIco - hardCapPreIco
                                  require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                  else:
                      require block.timestamp > icoStartTime
                      if block.timestamp > preIcoStartTime:
                          if block.timestamp > preIcoFinishTime:
                              require block.timestamp > icoStartTime
                              require not stor29
                              if block.timestamp <= preIcoFinishTime:
                                  require hardCapPreIco <= hardCapIco
                                  require icoSoldTokens <= hardCapIco - hardCapPreIco
                                  require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                              else:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                                  require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                          else:
                              require preIcoSoldTokens <= hardCapPreIco
                              if hardCapPreIco - preIcoSoldTokens > 0:
                                  if block.timestamp > preIcoStartTime:
                                      require call.value + stor12[caller] >= stor12[caller]
                                      if call.value + stor12[caller] > maxInvestments:
                                          require stor12[caller] <= maxInvestments
                                          require maxInvestments - stor12[caller] <= call.value
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      require call.value + icoInvestors[caller] >= icoInvestors[caller]
                                      if call.value + icoInvestors[caller] > maxInvestments:
                                          require icoInvestors[caller] <= maxInvestments
                                          require maxInvestments - icoInvestors[caller] <= call.value
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if call.value:
                                  if block.timestamp > preIcoStartTime:
                                  else:
                              else:
                                  require block.timestamp > icoStartTime
                                  require not stor29
                                  if block.timestamp > preIcoFinishTime:
                                      require icoSoldTokens <= hardCapIco
                                      require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require hardCapPreIco <= hardCapIco
                                  require icoSoldTokens <= hardCapIco - hardCapPreIco
                      else:
                          require block.timestamp > icoStartTime
                          require not stor29
                          if block.timestamp > preIcoFinishTime:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                              if block.timestamp > preIcoStartTime:
                                  require call.value + stor12[caller] >= stor12[caller]
                              else:
                                  require call.value + icoInvestors[caller] >= icoInvestors[caller]
                          else:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                              if block.timestamp > preIcoStartTime:
                                  require call.value + stor12[caller] >= stor12[caller]
                                  if call.value + stor12[caller] > maxInvestments:
                              else:
                                  require call.value + icoInvestors[caller] >= icoInvestors[caller]
                                  if call.value + icoInvestors[caller] > maxInvestments:
      else:
          if not stor9:
              if block.timestamp < preIcoFinishTime:
                  if block.timestamp > preIcoFinishTime:
                      require stor9
                      require not stor29
                      if block.timestamp > preIcoFinishTime:
                          require icoSoldTokens <= hardCapIco
                          require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                          require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require hardCapPreIco <= hardCapIco
                          require icoSoldTokens <= hardCapIco - hardCapPreIco
                          require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          if block.timestamp >= preIcoFinishTime:
                  else:
                      require preIcoSoldTokens <= hardCapPreIco
                      if hardCapPreIco - preIcoSoldTokens > 0:
                          if block.timestamp < preIcoFinishTime:
                              if call.value + stor12[caller] >= stor12[caller]:
                                  if call.value + stor12[caller] <= maxInvestments:
                                      if block.timestamp < preIcoFinishTime:
                                          if call.value:
                                              require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if call.value:
                                              require exchangeRateIco * call.value / call.value == exchangeRateIco
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      ('iszero', 'callvalue')
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if stor12[caller] <= maxInvestments:
                                      if maxInvestments - stor12[caller] <= call.value:
                                          if call.value - maxInvestments + stor12[caller] >= 0:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                  if call.value + icoInvestors[caller] <= maxInvestments:
                                      if block.timestamp < preIcoFinishTime:
                                          if call.value:
                                              require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if call.value:
                                              require exchangeRateIco * call.value / call.value == exchangeRateIco
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      ('iszero', 'callvalue')
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if icoInvestors[caller] <= maxInvestments:
                                      if maxInvestments - icoInvestors[caller] <= call.value:
                                          if call.value - maxInvestments + icoInvestors[caller] >= 0:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require stor9
                      require not stor29
                      if block.timestamp <= preIcoFinishTime:
                          require hardCapPreIco <= hardCapIco
                          require icoSoldTokens <= hardCapIco - hardCapPreIco
                          require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                      else:
                          require icoSoldTokens <= hardCapIco
                          require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                          require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
              else:
                  require stor9
                  if block.timestamp >= preIcoFinishTime:
                      require stor9
                      require not stor29
                      if block.timestamp <= preIcoFinishTime:
                          require hardCapPreIco <= hardCapIco
                          require icoSoldTokens <= hardCapIco - hardCapPreIco
                          require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          if block.timestamp < preIcoFinishTime:
                              if call.value + stor12[caller] >= stor12[caller]:
                                  if call.value + stor12[caller] <= maxInvestments:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if stor12[caller] <= maxInvestments:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                  if call.value + icoInvestors[caller] <= maxInvestments:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if icoInvestors[caller] <= maxInvestments:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require icoSoldTokens <= hardCapIco
                      require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                      require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      if block.timestamp < preIcoFinishTime:
                          require call.value + stor12[caller] >= stor12[caller]
                          if call.value + stor12[caller] > maxInvestments:
                      else:
                          require call.value + icoInvestors[caller] >= icoInvestors[caller]
                          if call.value + icoInvestors[caller] > maxInvestments:
                  else:
                      if block.timestamp > preIcoFinishTime:
                          require stor9
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp < preIcoFinishTime:
                                  require call.value + stor12[caller] >= stor12[caller]
                                  if call.value + stor12[caller] <= maxInvestments:
                                      if block.timestamp < preIcoFinishTime:
                                          if call.value:
                                              require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if call.value:
                                              require exchangeRateIco * call.value / call.value == exchangeRateIco
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      ('iszero', 'callvalue')
                                  else:
                                      require stor12[caller] <= maxInvestments
                                      require maxInvestments - stor12[caller] <= call.value
                              else:
                                  require call.value + icoInvestors[caller] >= icoInvestors[caller]
                                  if call.value + icoInvestors[caller] <= maxInvestments:
                                      if block.timestamp < preIcoFinishTime:
                                          if call.value:
                                              require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if call.value:
                                              require exchangeRateIco * call.value / call.value == exchangeRateIco
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      ('iszero', 'callvalue')
                                  else:
                                      require icoInvestors[caller] <= maxInvestments
                                      require maxInvestments - icoInvestors[caller] <= call.value
                          else:
                              require stor9
                              require not stor29
                              if block.timestamp > preIcoFinishTime:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              else:
                                  require hardCapPreIco <= hardCapIco
                                  require icoSoldTokens <= hardCapIco - hardCapPreIco
                                  require hardCapIco - hardCapPreIco - icoSoldTokens > 0
          else:
              if block.timestamp > icoStartTime:
                  if block.timestamp < preIcoFinishTime:
                      if block.timestamp > preIcoFinishTime:
                          require block.timestamp < stor8
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp < preIcoFinishTime:
                                  require call.value + stor12[caller] >= stor12[caller]
                                  if call.value + stor12[caller] > maxInvestments:
                                      require stor12[caller] <= maxInvestments
                                      require maxInvestments - stor12[caller] <= call.value
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  require call.value + icoInvestors[caller] >= icoInvestors[caller]
                                  if call.value + icoInvestors[caller] > maxInvestments:
                                      require icoInvestors[caller] <= maxInvestments
                                      require maxInvestments - icoInvestors[caller] <= call.value
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if call.value:
                              if block.timestamp < preIcoFinishTime:
                              else:
                          else:
                              require block.timestamp < stor8
                              require not stor29
                              if block.timestamp > preIcoFinishTime:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                  else:
                      require block.timestamp < stor8
                      if block.timestamp < preIcoFinishTime:
                          if block.timestamp <= preIcoFinishTime:
                              require preIcoSoldTokens <= hardCapPreIco
                              if hardCapPreIco - preIcoSoldTokens > 0:
                                  if block.timestamp < preIcoFinishTime:
                                      if call.value + stor12[caller] >= stor12[caller]:
                                          if call.value + stor12[caller] <= maxInvestments:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if stor12[caller] <= maxInvestments:
                                              if maxInvestments - stor12[caller] <= call.value:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if call.value + icoInvestors[caller] >= icoInvestors[caller]:
                                          if call.value + icoInvestors[caller] <= maxInvestments:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                          if icoInvestors[caller] <= maxInvestments:
                                              if maxInvestments - icoInvestors[caller] <= call.value:
                                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  require block.timestamp < stor8
                                  require not stor29
                                  if block.timestamp <= preIcoFinishTime:
                                      if hardCapPreIco <= hardCapIco:
                                          if icoSoldTokens <= hardCapIco - hardCapPreIco:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if icoSoldTokens <= hardCapIco:
                                          if preIcoSoldTokens <= hardCapIco - icoSoldTokens:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                          require block.timestamp < stor8
                          require not stor29
                          if block.timestamp > preIcoFinishTime:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                          else:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                      else:
                          require block.timestamp < stor8
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                          if block.timestamp < preIcoFinishTime:
                              require call.value + stor12[caller] >= stor12[caller]
                          else:
                              require call.value + icoInvestors[caller] >= icoInvestors[caller]
              else:
                  if block.timestamp < preIcoFinishTime:
                      if block.timestamp > preIcoFinishTime:
                          require block.timestamp > icoStartTime
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp < preIcoFinishTime:
                                  require call.value + stor12[caller] >= stor12[caller]
                                  if call.value + stor12[caller] <= maxInvestments:
                                      if block.timestamp < preIcoFinishTime:
                                          if call.value:
                                              require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if call.value:
                                              require exchangeRateIco * call.value / call.value == exchangeRateIco
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      ('iszero', 'callvalue')
                                  else:
                                      require stor12[caller] <= maxInvestments
                                      require maxInvestments - stor12[caller] <= call.value
                              else:
                                  require call.value + icoInvestors[caller] >= icoInvestors[caller]
                                  if call.value + icoInvestors[caller] <= maxInvestments:
                                      if block.timestamp < preIcoFinishTime:
                                          if call.value:
                                              require exchangeRatePreIco * call.value / call.value == exchangeRatePreIco
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if call.value:
                                              require exchangeRateIco * call.value / call.value == exchangeRateIco
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      ('iszero', 'callvalue')
                                  else:
                                      require icoInvestors[caller] <= maxInvestments
                                      require maxInvestments - icoInvestors[caller] <= call.value
                          else:
                              require block.timestamp > icoStartTime
                              require not stor29
                              if block.timestamp > preIcoFinishTime:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              else:
                                  require hardCapPreIco <= hardCapIco
                                  require icoSoldTokens <= hardCapIco - hardCapPreIco
                                  require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                  else:
                      require block.timestamp > icoStartTime
                      if block.timestamp < preIcoFinishTime:
                          if block.timestamp > preIcoFinishTime:
                              require block.timestamp > icoStartTime
                              require not stor29
                              if block.timestamp <= preIcoFinishTime:
                                  require hardCapPreIco <= hardCapIco
                                  require icoSoldTokens <= hardCapIco - hardCapPreIco
                                  require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                              else:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                                  require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                          else:
                              require preIcoSoldTokens <= hardCapPreIco
                              if hardCapPreIco - preIcoSoldTokens > 0:
                                  if block.timestamp < preIcoFinishTime:
                                      require call.value + stor12[caller] >= stor12[caller]
                                      if call.value + stor12[caller] > maxInvestments:
                                          require stor12[caller] <= maxInvestments
                                          require maxInvestments - stor12[caller] <= call.value
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      require call.value + icoInvestors[caller] >= icoInvestors[caller]
                                      if call.value + icoInvestors[caller] > maxInvestments:
                                          require icoInvestors[caller] <= maxInvestments
                                          require maxInvestments - icoInvestors[caller] <= call.value
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  if call.value:
                                  if block.timestamp < preIcoFinishTime:
                                  else:
                              else:
                                  require block.timestamp > icoStartTime
                                  require not stor29
                                  if block.timestamp > preIcoFinishTime:
                                      require icoSoldTokens <= hardCapIco
                                      require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require hardCapPreIco <= hardCapIco
                                  require icoSoldTokens <= hardCapIco - hardCapPreIco
                      else:
                          require block.timestamp > icoStartTime
                          require not stor29
                          if block.timestamp > preIcoFinishTime:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                              if block.timestamp < preIcoFinishTime:
                                  require call.value + stor12[caller] >= stor12[caller]
                              else:
                                  require call.value + icoInvestors[caller] >= icoInvestors[caller]
                          else:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                              if block.timestamp < preIcoFinishTime:
                                  require call.value + stor12[caller] >= stor12[caller]
                                  if call.value + stor12[caller] > maxInvestments:
                              else:
                                  require call.value + icoInvestors[caller] >= icoInvestors[caller]
                                  if call.value + icoInvestors[caller] > maxInvestments:
  else:
      if uint32(call.func_hash) == getBackendWallet():
          require not call.value
          return backendWalletAddress
      if icoInvestorsAddresses(uint256 ) == uint32(call.func_hash):
          require not call.value
          require _param1 < icoInvestors.length
          return icoInvestors[_param1]
      if exchangeRateIco() == uint32(call.func_hash):
          require not call.value
          return exchangeRateIco
      if maxInvestments() == uint32(call.func_hash):
          require not call.value
          return maxInvestments
      if RESERVED_TOKENS_ANGLE() == uint32(call.func_hash):
          require not call.value
          return 10000000 * 10^18
      if setBackendWallet(address _backendWallet) == uint32(call.func_hash):
          require not call.value
          require owner == caller
          require address(_param1)
          backendWalletAddress = address(_param1)
          stop
      if getIcoTokenHoldersAddressesCount() == uint32(call.func_hash):
          require not call.value
          return icoTokenHolders.length
      if isIcoStage() == uint32(call.func_hash):
          require not call.value
          if not stor9:
              return bool(stor9)
          if block.timestamp <= icoStartTime:
              return (block.timestamp > icoStartTime)
          return (block.timestamp < stor8)
      if thirdPartyInvestments(address _addr, uint256 _value) == uint32(call.func_hash):
          require not call.value
          require ext_code.size(whitelistAddress)
          call whitelistAddress.isWhitelisted(address _user) with:
               gas gas_remaining - 710 wei
              args address(_param1)
          require ext_call.success
          require ext_call.return_data[0]
          require not paused
          if backendWalletAddress == caller:
              require address(_param1)
              require _param2 > 0
              if block.timestamp <= preIcoStartTime:
                  if not stor9:
                      if block.timestamp <= preIcoStartTime:
                          require stor9
                          if block.timestamp <= preIcoStartTime:
                              require stor9
                              require not stor29
                              if block.timestamp <= preIcoFinishTime:
                                  if hardCapPreIco <= hardCapIco:
                                      if icoSoldTokens <= hardCapIco - hardCapPreIco:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if icoSoldTokens <= hardCapIco:
                                      if preIcoSoldTokens <= hardCapIco - icoSoldTokens:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                      if block.timestamp > preIcoFinishTime:
                          require stor9
                          if not stor29:
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens <= 0:
                              require stor9
                  else:
                      if block.timestamp <= icoStartTime:
                          if block.timestamp > preIcoStartTime:
                              if block.timestamp > preIcoFinishTime:
                                  require block.timestamp > icoStartTime
                                  if not stor29:
                              else:
                                  require preIcoSoldTokens <= hardCapPreIco
                                  if hardCapPreIco - preIcoSoldTokens <= 0:
                                      require block.timestamp > icoStartTime
                          else:
                              require block.timestamp > icoStartTime
                              if block.timestamp <= preIcoStartTime:
                                  require block.timestamp > icoStartTime
                                  require not stor29
                                  if block.timestamp <= preIcoFinishTime:
                                      if hardCapPreIco <= hardCapIco:
                                          if icoSoldTokens <= hardCapIco - hardCapPreIco:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if icoSoldTokens <= hardCapIco:
                                          if preIcoSoldTokens <= hardCapIco - icoSoldTokens:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  revert
                              if block.timestamp > preIcoFinishTime:
                                  require block.timestamp > icoStartTime
                              else:
                                  require preIcoSoldTokens <= hardCapPreIco
                                  if hardCapPreIco - preIcoSoldTokens <= 0:
                                      require block.timestamp > icoStartTime
                      else:
                          if block.timestamp > preIcoStartTime:
                              if block.timestamp > preIcoFinishTime:
                                  require block.timestamp < stor8
                              else:
                                  require preIcoSoldTokens <= hardCapPreIco
                                  if hardCapPreIco - preIcoSoldTokens <= 0:
                                      require block.timestamp < stor8
                          else:
                              require block.timestamp < stor8
                              if block.timestamp > preIcoStartTime:
                                  if block.timestamp > preIcoFinishTime:
                                      require block.timestamp < stor8
                                  else:
                                      require preIcoSoldTokens <= hardCapPreIco
                                      if hardCapPreIco - preIcoSoldTokens <= 0:
                              else:
                                  require block.timestamp < stor8
                                  require not stor29
                                  if block.timestamp <= preIcoFinishTime:
                                      require hardCapPreIco <= hardCapIco
                                  else:
                                      require icoSoldTokens <= hardCapIco
              else:
                  if not stor9:
                      if block.timestamp >= preIcoFinishTime:
                          require stor9
                          if block.timestamp >= preIcoFinishTime:
                              require stor9
                              require not stor29
                              if block.timestamp <= preIcoFinishTime:
                                  if hardCapPreIco <= hardCapIco:
                                      if icoSoldTokens <= hardCapIco - hardCapPreIco:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if icoSoldTokens <= hardCapIco:
                                      if preIcoSoldTokens <= hardCapIco - icoSoldTokens:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                      if block.timestamp > preIcoFinishTime:
                          require stor9
                          if not stor29:
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens <= 0:
                              require stor9
                  else:
                      if block.timestamp <= icoStartTime:
                          if block.timestamp < preIcoFinishTime:
                              if block.timestamp > preIcoFinishTime:
                                  require block.timestamp > icoStartTime
                                  if not stor29:
                              else:
                                  require preIcoSoldTokens <= hardCapPreIco
                                  if hardCapPreIco - preIcoSoldTokens <= 0:
                                      require block.timestamp > icoStartTime
                          else:
                              require block.timestamp > icoStartTime
                              if block.timestamp >= preIcoFinishTime:
                                  require block.timestamp > icoStartTime
                                  require not stor29
                                  if block.timestamp <= preIcoFinishTime:
                                      if hardCapPreIco <= hardCapIco:
                                          if icoSoldTokens <= hardCapIco - hardCapPreIco:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if icoSoldTokens <= hardCapIco:
                                          if preIcoSoldTokens <= hardCapIco - icoSoldTokens:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  revert
                              if block.timestamp > preIcoFinishTime:
                                  require block.timestamp > icoStartTime
                              else:
                                  require preIcoSoldTokens <= hardCapPreIco
                                  if hardCapPreIco - preIcoSoldTokens <= 0:
                                      require block.timestamp > icoStartTime
                      else:
                          if block.timestamp < preIcoFinishTime:
                              if block.timestamp > preIcoFinishTime:
                                  require block.timestamp < stor8
                              else:
                                  require preIcoSoldTokens <= hardCapPreIco
                                  if hardCapPreIco - preIcoSoldTokens <= 0:
                                      require block.timestamp < stor8
                          else:
                              require block.timestamp < stor8
                              if block.timestamp < preIcoFinishTime:
                                  if block.timestamp > preIcoFinishTime:
                                      require block.timestamp < stor8
                                  else:
                                      require preIcoSoldTokens <= hardCapPreIco
                                      if hardCapPreIco - preIcoSoldTokens <= 0:
                              else:
                                  require block.timestamp < stor8
                                  require not stor29
                                  if block.timestamp <= preIcoFinishTime:
                                      require hardCapPreIco <= hardCapIco
                                  else:
                                      require icoSoldTokens <= hardCapIco
          else:
              require owner == caller
              require address(_param1)
              require _param2 > 0
              if block.timestamp <= preIcoStartTime:
                  if not stor9:
                      if block.timestamp > preIcoStartTime:
                          if block.timestamp > preIcoFinishTime:
                              require stor9
                              if not stor29:
                          else:
                              require preIcoSoldTokens <= hardCapPreIco
                              if hardCapPreIco - preIcoSoldTokens <= 0:
                                  require stor9
                      else:
                          require stor9
                          if block.timestamp <= preIcoStartTime:
                              require stor9
                              require not stor29
                              if block.timestamp <= preIcoFinishTime:
                                  if hardCapPreIco <= hardCapIco:
                                      if icoSoldTokens <= hardCapIco - hardCapPreIco:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if icoSoldTokens <= hardCapIco:
                                      if preIcoSoldTokens <= hardCapIco - icoSoldTokens:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                          if block.timestamp > preIcoFinishTime:
                              require stor9
                          else:
                              require preIcoSoldTokens <= hardCapPreIco
                              if hardCapPreIco - preIcoSoldTokens <= 0:
                                  require stor9
                  else:
                      if block.timestamp > icoStartTime:
                          if block.timestamp <= preIcoStartTime:
                              require block.timestamp < stor8
                              if block.timestamp <= preIcoStartTime:
                                  require block.timestamp < stor8
                                  require not stor29
                                  if block.timestamp <= preIcoFinishTime:
                                      if hardCapPreIco <= hardCapIco:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if icoSoldTokens <= hardCapIco:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  revert
                          if block.timestamp > preIcoFinishTime:
                              require block.timestamp < stor8
                          else:
                              require preIcoSoldTokens <= hardCapPreIco
                              if hardCapPreIco - preIcoSoldTokens <= 0:
                      else:
                          if block.timestamp > preIcoStartTime:
                              if block.timestamp > preIcoFinishTime:
                                  require block.timestamp > icoStartTime
                              else:
                                  require preIcoSoldTokens <= hardCapPreIco
                                  if hardCapPreIco - preIcoSoldTokens <= 0:
                                      require block.timestamp > icoStartTime
                          else:
                              require block.timestamp > icoStartTime
                              if block.timestamp > preIcoStartTime:
                                  if block.timestamp > preIcoFinishTime:
                                      require block.timestamp > icoStartTime
                                  else:
                                      require preIcoSoldTokens <= hardCapPreIco
                                      if hardCapPreIco - preIcoSoldTokens <= 0:
                              else:
                                  require block.timestamp > icoStartTime
                                  require not stor29
                                  if block.timestamp <= preIcoFinishTime:
                                      require hardCapPreIco <= hardCapIco
                                  else:
                                      require icoSoldTokens <= hardCapIco
              else:
                  if not stor9:
                      if block.timestamp < preIcoFinishTime:
                          if block.timestamp > preIcoFinishTime:
                              require stor9
                              if not stor29:
                          else:
                              require preIcoSoldTokens <= hardCapPreIco
                              if hardCapPreIco - preIcoSoldTokens <= 0:
                                  require stor9
                      else:
                          require stor9
                          if block.timestamp >= preIcoFinishTime:
                              require stor9
                              require not stor29
                              if block.timestamp <= preIcoFinishTime:
                                  if hardCapPreIco <= hardCapIco:
                                      if icoSoldTokens <= hardCapIco - hardCapPreIco:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if icoSoldTokens <= hardCapIco:
                                      if preIcoSoldTokens <= hardCapIco - icoSoldTokens:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                          if block.timestamp > preIcoFinishTime:
                              require stor9
                          else:
                              require preIcoSoldTokens <= hardCapPreIco
                              if hardCapPreIco - preIcoSoldTokens <= 0:
                                  require stor9
                  else:
                      if block.timestamp > icoStartTime:
                          if block.timestamp >= preIcoFinishTime:
                              require block.timestamp < stor8
                              if block.timestamp >= preIcoFinishTime:
                                  require block.timestamp < stor8
                                  require not stor29
                                  if block.timestamp <= preIcoFinishTime:
                                      if hardCapPreIco <= hardCapIco:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  else:
                                      if icoSoldTokens <= hardCapIco:
                                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  revert
                          if block.timestamp > preIcoFinishTime:
                              require block.timestamp < stor8
                          else:
                              require preIcoSoldTokens <= hardCapPreIco
                              if hardCapPreIco - preIcoSoldTokens <= 0:
                      else:
                          if block.timestamp < preIcoFinishTime:
                              if block.timestamp > preIcoFinishTime:
                                  require block.timestamp > icoStartTime
                              else:
                                  require preIcoSoldTokens <= hardCapPreIco
                                  if hardCapPreIco - preIcoSoldTokens <= 0:
                                      require block.timestamp > icoStartTime
                          else:
                              require block.timestamp > icoStartTime
                              if block.timestamp < preIcoFinishTime:
                                  if block.timestamp > preIcoFinishTime:
                                      require block.timestamp > icoStartTime
                                  else:
                                      require preIcoSoldTokens <= hardCapPreIco
                                      if hardCapPreIco - preIcoSoldTokens <= 0:
                              else:
                                  require block.timestamp > icoStartTime
                                  require not stor29
                                  if block.timestamp <= preIcoFinishTime:
                                      require hardCapPreIco <= hardCapIco
                                  else:
                                      require icoSoldTokens <= hardCapIco
      else:
          if preIcoInvestorsAddresses(uint256 _param1) == uint32(call.func_hash):
              require not call.value
              require _param1 < preIcoInvestors.length
              return preIcoInvestors[_param1]
          if preIcoTokenHoldersAddresses(uint256 _param1) == uint32(call.func_hash):
              require not call.value
              require _param1 < preIcoTokenHolders.length
              return preIcoTokenHolders[_param1]
          if HARDCAP_TOKENS_ICO() == uint32(call.func_hash):
              require not call.value
              return 70000000 * 10^18
          if guardInterval() == uint32(call.func_hash):
              require not call.value
              return guardInterval
          if preIcoFinishTime() == uint32(call.func_hash):
              require not call.value
              return preIcoFinishTime
          if preIcoSoldTokens() == uint32(call.func_hash):
              require not call.value
              return preIcoSoldTokens
          if preIcoTokenHolders(address _param1) == uint32(call.func_hash):
              require not call.value
              return preIcoTokenHolders[address(_param1)]
          if HARDCAP_TOKENS_PRE_ICO() == uint32(call.func_hash):
              require not call.value
              return 10000000 * 10^18
          if exchangeRatePreIco() == uint32(call.func_hash):
              require not call.value
              return exchangeRatePreIco
          if unpause() == uint32(call.func_hash):
              require not call.value
              require owner == caller
              require paused
              paused = 0
              log Unpause()
              stop
          if minCap() == uint32(call.func_hash):
              require not call.value
              return minCap
          if RESERVED_TOKENS_BACE_TEAM() == uint32(call.func_hash):
              require not call.value
              return 20000000 * 10^18
          if icoSoldTokens() == uint32(call.func_hash):
              require not call.value
              return icoSoldTokens
          if getPreIcoTokenHoldersAddressesCount() == uint32(call.func_hash):
              require not call.value
              return preIcoTokenHolders.length
          if setPreIcoHardCap(uint256 _newPreIcoHardCap) == uint32(call.func_hash):
              require not call.value
              require owner == caller
              require uint8(stor4.field_0)
              require block.timestamp < preIcoFinishTime
              require _param1 <= hardCapIco
              hardCapPreIco = _param1
              stop
          if refund() == uint32(call.func_hash):
              require not call.value
              require stor9
              require block.timestamp > stor8
              require preIcoSoldTokens + icoSoldTokens >= icoSoldTokens
              require preIcoSoldTokens + icoSoldTokens < minCap
              require guardInterval + stor8 >= stor8
              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
          if guardIntervalFinished() == uint32(call.func_hash):
              require not call.value
              require guardInterval + stor8 >= stor8
              return (block.timestamp > guardInterval + stor8)
          if paused() == uint32(call.func_hash):
              require not call.value
              return bool(paused)
          if hardCapIco() == uint32(call.func_hash):
              require not call.value
              return hardCapIco
          if hardCapPreIco() == uint32(call.func_hash):
              require not call.value
              return hardCapPreIco
          if setWithdrawalWallet(address _withdrawalWallet) == uint32(call.func_hash):
              require not call.value
              require owner == caller
              require address(_param1)
              stor10 = address(_param1)
              stop
          if PREICO_BONUS() == uint32(call.func_hash):
              require not call.value
              return 20
          if tokensRemainingIco() == uint32(call.func_hash):
              require not call.value
              if stor29:
                  return 0
              if block.timestamp <= preIcoFinishTime:
                  if hardCapPreIco <= hardCapIco:
                      if icoSoldTokens <= hardCapIco - hardCapPreIco:
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              else:
                  if icoSoldTokens <= hardCapIco:
                      if preIcoSoldTokens <= hardCapIco - icoSoldTokens:
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              revert
          if icoTokenHoldersAddresses(uint256 _param1) == uint32(call.func_hash):
              require not call.value
              require _param1 < icoTokenHolders.length
              return icoTokenHolders[_param1]
          if pause() == uint32(call.func_hash):
              require not call.value
              require owner == caller
              require not paused
              paused = 1
              log Pause()
              stop
          if owner() == uint32(call.func_hash):
              require not call.value
              return owner
          if getPreIcoInvestorsAddressesCount() == uint32(call.func_hash):
              require not call.value
              return preIcoInvestors.length
          if preIcoStartTime() == uint32(call.func_hash):
              require not call.value
              return preIcoStartTime
          if BACE_ETH() == uint32(call.func_hash):
              require not call.value
              return 1800
          if getIcoInvestorsAddressesCount() == uint32(call.func_hash):
              require not call.value
              return icoInvestors.length
          if whitelist() == uint32(call.func_hash):
              require not call.value
              return whitelistAddress
          if burnUnsoldTokens() == uint32(call.func_hash):
              require not call.value
              require owner == caller
          else:
              if preIcoTotalCollected() == uint32(call.func_hash):
                  require not call.value
              else:
                  if uint32(call.func_hash) != sellTokens():
                      if uint32(call.func_hash) != icoInvestors(address _param1):
  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)

def thirdPartyInvestments(address _addr, uint256 _value): # not payable
  require ext_code.size(whitelistAddress)
  call whitelistAddress.isWhitelisted(address _user) with:
       gas gas_remaining - 710 wei
      args _addr
  require ext_call.success
  require ext_call.return_data[0]
  require not paused
  if backendWalletAddress == caller:
      require _addr
      require _value > 0
      if block.timestamp <= preIcoStartTime:
          if not stor9:
              if block.timestamp > preIcoStartTime:
                  if block.timestamp > preIcoFinishTime:
                      require stor9
                      require not stor29
                      if block.timestamp <= preIcoFinishTime:
                          require hardCapPreIco <= hardCapIco
                          require icoSoldTokens <= hardCapIco - hardCapPreIco
                          require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                      else:
                          require icoSoldTokens <= hardCapIco
                          require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                          require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                  else:
                      require preIcoSoldTokens <= hardCapPreIco
                      if hardCapPreIco - preIcoSoldTokens > 0:
                          if block.timestamp > preIcoStartTime:
                              require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                              if maxInvestments:
                                  require exchangeRatePreIco * maxInvestments / maxInvestments == exchangeRatePreIco
                                  require exchangeRatePreIco * maxInvestments >= _value + preIcoTokenHolders[address(_addr)]
                              else:
                                  require 0 >= _value + preIcoTokenHolders[address(_addr)]
                                  if stor3:
                          else:
                              require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                              if maxInvestments:
                                  require exchangeRateIco * maxInvestments / maxInvestments == exchangeRateIco
                                  require exchangeRateIco * maxInvestments >= _value + stor20[address(_addr)]
                              else:
                                  require 0 >= _value + stor20[address(_addr)]
                                  if stor3:
                      else:
                          require stor9
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
              else:
                  require stor9
                  if block.timestamp <= preIcoStartTime:
                      require stor9
                      require not stor29
                      if block.timestamp <= preIcoFinishTime:
                          require hardCapPreIco <= hardCapIco
                          require icoSoldTokens <= hardCapIco - hardCapPreIco
                          require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                      else:
                          require icoSoldTokens <= hardCapIco
                          require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                          require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      if block.timestamp > preIcoStartTime:
                          require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                      else:
                          require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                  else:
                      if block.timestamp > preIcoFinishTime:
                          require stor9
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp > preIcoStartTime:
                                  require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRatePreIco * maxInvestments / maxInvestments == exchangeRatePreIco
                                      require exchangeRatePreIco * maxInvestments >= _value + preIcoTokenHolders[address(_addr)]
                                  else:
                                      require 0 >= _value + preIcoTokenHolders[address(_addr)]
                              else:
                                  require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRateIco * maxInvestments / maxInvestments == exchangeRateIco
                                      require exchangeRateIco * maxInvestments >= _value + stor20[address(_addr)]
                                  else:
                                      require 0 >= _value + stor20[address(_addr)]
                          else:
                              require stor9
                              require not stor29
                              if block.timestamp <= preIcoFinishTime:
                                  require hardCapPreIco <= hardCapIco
                                  require icoSoldTokens <= hardCapIco - hardCapPreIco
                                  require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                              else:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                                  require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
          else:
              if block.timestamp > icoStartTime:
                  if block.timestamp > preIcoStartTime:
                      if block.timestamp > preIcoFinishTime:
                          require block.timestamp < stor8
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp > preIcoStartTime:
                                  require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRatePreIco * maxInvestments / maxInvestments == exchangeRatePreIco
                                  else:
                                      require 0 >= _value + preIcoTokenHolders[address(_addr)]
                              else:
                                  require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRateIco * maxInvestments / maxInvestments == exchangeRateIco
                                  else:
                                      require 0 >= _value + stor20[address(_addr)]
                          else:
                              require block.timestamp < stor8
                              require not stor29
                              if block.timestamp > preIcoFinishTime:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              else:
                                  require hardCapPreIco <= hardCapIco
                                  require icoSoldTokens <= hardCapIco - hardCapPreIco
                                  require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                  else:
                      require block.timestamp < stor8
                      if block.timestamp <= preIcoStartTime:
                          require block.timestamp < stor8
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              if hardCapPreIco <= hardCapIco:
                                  if icoSoldTokens <= hardCapIco - hardCapPreIco:
                                      require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                                      if block.timestamp > preIcoStartTime:
                                          if _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if _value + stor20[address(_addr)] >= stor20[address(_addr)]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if icoSoldTokens <= hardCapIco:
                                  if preIcoSoldTokens <= hardCapIco - icoSoldTokens:
                                      require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                                      if block.timestamp > preIcoStartTime:
                                          if _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if _value + stor20[address(_addr)] >= stor20[address(_addr)]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      if block.timestamp > preIcoFinishTime:
                          require block.timestamp < stor8
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp > preIcoStartTime:
                                  require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRatePreIco * maxInvestments / maxInvestments == exchangeRatePreIco
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require 0 >= _value + preIcoTokenHolders[address(_addr)]
                              else:
                                  require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRateIco * maxInvestments / maxInvestments == exchangeRateIco
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require 0 >= _value + stor20[address(_addr)]
                          else:
                              require block.timestamp < stor8
                              require not stor29
                              if block.timestamp > preIcoFinishTime:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
              else:
                  if block.timestamp > preIcoStartTime:
                      if block.timestamp > preIcoFinishTime:
                          require block.timestamp > icoStartTime
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp > preIcoStartTime:
                                  require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRatePreIco * maxInvestments / maxInvestments == exchangeRatePreIco
                                      require exchangeRatePreIco * maxInvestments >= _value + preIcoTokenHolders[address(_addr)]
                                  else:
                                      require 0 >= _value + preIcoTokenHolders[address(_addr)]
                              else:
                                  require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRateIco * maxInvestments / maxInvestments == exchangeRateIco
                                      require exchangeRateIco * maxInvestments >= _value + stor20[address(_addr)]
                                  else:
                                      require 0 >= _value + stor20[address(_addr)]
                          else:
                              require block.timestamp > icoStartTime
                              require not stor29
                              if block.timestamp <= preIcoFinishTime:
                                  require hardCapPreIco <= hardCapIco
                                  require icoSoldTokens <= hardCapIco - hardCapPreIco
                                  require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                              else:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                                  require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                  else:
                      require block.timestamp > icoStartTime
                      if block.timestamp <= preIcoStartTime:
                          require block.timestamp > icoStartTime
                          require not stor29
                          if block.timestamp > preIcoFinishTime:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                              if block.timestamp > preIcoStartTime:
                                  if _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if _value + stor20[address(_addr)] >= stor20[address(_addr)]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                          require hardCapPreIco <= hardCapIco
                          require icoSoldTokens <= hardCapIco - hardCapPreIco
                          require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          if block.timestamp > preIcoStartTime:
                              require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                          else:
                              require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                      else:
                          if block.timestamp > preIcoFinishTime:
                              require block.timestamp > icoStartTime
                              require not stor29
                              if block.timestamp <= preIcoFinishTime:
                                  require hardCapPreIco <= hardCapIco
                                  require icoSoldTokens <= hardCapIco - hardCapPreIco
                                  require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                              else:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                                  require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                          else:
                              require preIcoSoldTokens <= hardCapPreIco
                              if hardCapPreIco - preIcoSoldTokens > 0:
                                  if block.timestamp > preIcoStartTime:
                                      require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                                      if maxInvestments:
                                          require exchangeRatePreIco * maxInvestments / maxInvestments == exchangeRatePreIco
                                      else:
                                          require 0 >= _value + preIcoTokenHolders[address(_addr)]
                                  else:
                                      require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                                      if maxInvestments:
                                          require exchangeRateIco * maxInvestments / maxInvestments == exchangeRateIco
                                      else:
                                          require 0 >= _value + stor20[address(_addr)]
                              else:
                                  require block.timestamp > icoStartTime
                                  require not stor29
                                  if block.timestamp > preIcoFinishTime:
                                      require icoSoldTokens <= hardCapIco
                                      require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                                  else:
                                      require hardCapPreIco <= hardCapIco
                                      require icoSoldTokens <= hardCapIco - hardCapPreIco
                                      require hardCapIco - hardCapPreIco - icoSoldTokens > 0
      else:
          if not stor9:
              if block.timestamp < preIcoFinishTime:
                  if block.timestamp > preIcoFinishTime:
                      require stor9
                      require not stor29
                      if block.timestamp <= preIcoFinishTime:
                          require hardCapPreIco <= hardCapIco
                          require icoSoldTokens <= hardCapIco - hardCapPreIco
                          require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                      else:
                          require icoSoldTokens <= hardCapIco
                          require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                          require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                  else:
                      require preIcoSoldTokens <= hardCapPreIco
                      if hardCapPreIco - preIcoSoldTokens > 0:
                          if block.timestamp < preIcoFinishTime:
                              require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                              if maxInvestments:
                                  require exchangeRatePreIco * maxInvestments / maxInvestments == exchangeRatePreIco
                                  require exchangeRatePreIco * maxInvestments >= _value + preIcoTokenHolders[address(_addr)]
                              else:
                                  require 0 >= _value + preIcoTokenHolders[address(_addr)]
                                  if stor3:
                          else:
                              require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                              if maxInvestments:
                                  require exchangeRateIco * maxInvestments / maxInvestments == exchangeRateIco
                                  require exchangeRateIco * maxInvestments >= _value + stor20[address(_addr)]
                              else:
                                  require 0 >= _value + stor20[address(_addr)]
                                  if stor3:
                      else:
                          require stor9
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
              else:
                  require stor9
                  if block.timestamp >= preIcoFinishTime:
                      require stor9
                      require not stor29
                      if block.timestamp <= preIcoFinishTime:
                          require hardCapPreIco <= hardCapIco
                          require icoSoldTokens <= hardCapIco - hardCapPreIco
                          require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                      else:
                          require icoSoldTokens <= hardCapIco
                          require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                          require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      if block.timestamp < preIcoFinishTime:
                          require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                      else:
                          require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                  else:
                      if block.timestamp > preIcoFinishTime:
                          require stor9
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp < preIcoFinishTime:
                                  require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRatePreIco * maxInvestments / maxInvestments == exchangeRatePreIco
                                      require exchangeRatePreIco * maxInvestments >= _value + preIcoTokenHolders[address(_addr)]
                                  else:
                                      require 0 >= _value + preIcoTokenHolders[address(_addr)]
                              else:
                                  require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRateIco * maxInvestments / maxInvestments == exchangeRateIco
                                      require exchangeRateIco * maxInvestments >= _value + stor20[address(_addr)]
                                  else:
                                      require 0 >= _value + stor20[address(_addr)]
                          else:
                              require stor9
                              require not stor29
                              if block.timestamp <= preIcoFinishTime:
                                  require hardCapPreIco <= hardCapIco
                                  require icoSoldTokens <= hardCapIco - hardCapPreIco
                                  require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                              else:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                                  require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
          else:
              if block.timestamp > icoStartTime:
                  if block.timestamp < preIcoFinishTime:
                      if block.timestamp > preIcoFinishTime:
                          require block.timestamp < stor8
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp < preIcoFinishTime:
                                  require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRatePreIco * maxInvestments / maxInvestments == exchangeRatePreIco
                                  else:
                                      require 0 >= _value + preIcoTokenHolders[address(_addr)]
                              else:
                                  require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRateIco * maxInvestments / maxInvestments == exchangeRateIco
                                  else:
                                      require 0 >= _value + stor20[address(_addr)]
                          else:
                              require block.timestamp < stor8
                              require not stor29
                              if block.timestamp > preIcoFinishTime:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              else:
                                  require hardCapPreIco <= hardCapIco
                                  require icoSoldTokens <= hardCapIco - hardCapPreIco
                                  require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                  else:
                      require block.timestamp < stor8
                      if block.timestamp >= preIcoFinishTime:
                          require block.timestamp < stor8
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              if hardCapPreIco <= hardCapIco:
                                  if icoSoldTokens <= hardCapIco - hardCapPreIco:
                                      require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                                      if block.timestamp < preIcoFinishTime:
                                          if _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if _value + stor20[address(_addr)] >= stor20[address(_addr)]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if icoSoldTokens <= hardCapIco:
                                  if preIcoSoldTokens <= hardCapIco - icoSoldTokens:
                                      require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                                      if block.timestamp < preIcoFinishTime:
                                          if _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if _value + stor20[address(_addr)] >= stor20[address(_addr)]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      if block.timestamp > preIcoFinishTime:
                          require block.timestamp < stor8
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp < preIcoFinishTime:
                                  require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRatePreIco * maxInvestments / maxInvestments == exchangeRatePreIco
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require 0 >= _value + preIcoTokenHolders[address(_addr)]
                              else:
                                  require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRateIco * maxInvestments / maxInvestments == exchangeRateIco
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require 0 >= _value + stor20[address(_addr)]
                          else:
                              require block.timestamp < stor8
                              require not stor29
                              if block.timestamp > preIcoFinishTime:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
              else:
                  if block.timestamp < preIcoFinishTime:
                      if block.timestamp > preIcoFinishTime:
                          require block.timestamp > icoStartTime
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp < preIcoFinishTime:
                                  require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRatePreIco * maxInvestments / maxInvestments == exchangeRatePreIco
                                      require exchangeRatePreIco * maxInvestments >= _value + preIcoTokenHolders[address(_addr)]
                                  else:
                                      require 0 >= _value + preIcoTokenHolders[address(_addr)]
                              else:
                                  require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRateIco * maxInvestments / maxInvestments == exchangeRateIco
                                      require exchangeRateIco * maxInvestments >= _value + stor20[address(_addr)]
                                  else:
                                      require 0 >= _value + stor20[address(_addr)]
                          else:
                              require block.timestamp > icoStartTime
                              require not stor29
                              if block.timestamp <= preIcoFinishTime:
                                  require hardCapPreIco <= hardCapIco
                                  require icoSoldTokens <= hardCapIco - hardCapPreIco
                                  require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                              else:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                                  require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                  else:
                      require block.timestamp > icoStartTime
                      if block.timestamp >= preIcoFinishTime:
                          require block.timestamp > icoStartTime
                          require not stor29
                          if block.timestamp > preIcoFinishTime:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                              if block.timestamp < preIcoFinishTime:
                                  if _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  if _value + stor20[address(_addr)] >= stor20[address(_addr)]:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              revert
                          require hardCapPreIco <= hardCapIco
                          require icoSoldTokens <= hardCapIco - hardCapPreIco
                          require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          if block.timestamp < preIcoFinishTime:
                              require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                          else:
                              require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                      else:
                          if block.timestamp > preIcoFinishTime:
                              require block.timestamp > icoStartTime
                              require not stor29
                              if block.timestamp <= preIcoFinishTime:
                                  require hardCapPreIco <= hardCapIco
                                  require icoSoldTokens <= hardCapIco - hardCapPreIco
                                  require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                              else:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                                  require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                          else:
                              require preIcoSoldTokens <= hardCapPreIco
                              if hardCapPreIco - preIcoSoldTokens > 0:
                                  if block.timestamp < preIcoFinishTime:
                                      require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                                      if maxInvestments:
                                          require exchangeRatePreIco * maxInvestments / maxInvestments == exchangeRatePreIco
                                      else:
                                          require 0 >= _value + preIcoTokenHolders[address(_addr)]
                                  else:
                                      require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                                      if maxInvestments:
                                          require exchangeRateIco * maxInvestments / maxInvestments == exchangeRateIco
                                      else:
                                          require 0 >= _value + stor20[address(_addr)]
                              else:
                                  require block.timestamp > icoStartTime
                                  require not stor29
                                  if block.timestamp > preIcoFinishTime:
                                      require icoSoldTokens <= hardCapIco
                                      require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                                  else:
                                      require hardCapPreIco <= hardCapIco
                                      require icoSoldTokens <= hardCapIco - hardCapPreIco
                                      require hardCapIco - hardCapPreIco - icoSoldTokens > 0
  else:
      require owner == caller
      require _addr
      require _value > 0
      if block.timestamp <= preIcoStartTime:
          if not stor9:
              if block.timestamp > preIcoStartTime:
                  if block.timestamp > preIcoFinishTime:
                      require stor9
                      require not stor29
                      if block.timestamp <= preIcoFinishTime:
                          require hardCapPreIco <= hardCapIco
                          require icoSoldTokens <= hardCapIco - hardCapPreIco
                          require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                      else:
                          require icoSoldTokens <= hardCapIco
                          require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                          require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                  else:
                      require preIcoSoldTokens <= hardCapPreIco
                      if hardCapPreIco - preIcoSoldTokens > 0:
                          if block.timestamp > preIcoStartTime:
                              require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                              if maxInvestments:
                                  require exchangeRatePreIco * maxInvestments / maxInvestments == exchangeRatePreIco
                                  require exchangeRatePreIco * maxInvestments >= _value + preIcoTokenHolders[address(_addr)]
                              else:
                                  require 0 >= _value + preIcoTokenHolders[address(_addr)]
                          else:
                              require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                              if maxInvestments:
                                  require exchangeRateIco * maxInvestments / maxInvestments == exchangeRateIco
                                  require exchangeRateIco * maxInvestments >= _value + stor20[address(_addr)]
                              else:
                                  require 0 >= _value + stor20[address(_addr)]
                      else:
                          require stor9
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
              else:
                  require stor9
                  if block.timestamp <= preIcoStartTime:
                      require stor9
                      require not stor29
                      if block.timestamp > preIcoFinishTime:
                          require icoSoldTokens <= hardCapIco
                          require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                          require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                          if block.timestamp > preIcoStartTime:
                              if _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if _value + stor20[address(_addr)] >= stor20[address(_addr)]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require hardCapPreIco <= hardCapIco
                      require icoSoldTokens <= hardCapIco - hardCapPreIco
                      require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                      if block.timestamp > preIcoStartTime:
                          require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                      else:
                          require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                  else:
                      if block.timestamp > preIcoFinishTime:
                          require stor9
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp > preIcoStartTime:
                                  require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRatePreIco * maxInvestments / maxInvestments == exchangeRatePreIco
                                  else:
                                      require 0 >= _value + preIcoTokenHolders[address(_addr)]
                              else:
                                  require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRateIco * maxInvestments / maxInvestments == exchangeRateIco
                                  else:
                                      require 0 >= _value + stor20[address(_addr)]
                          else:
                              require stor9
                              require not stor29
                              if block.timestamp > preIcoFinishTime:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              else:
                                  require hardCapPreIco <= hardCapIco
                                  require icoSoldTokens <= hardCapIco - hardCapPreIco
                                  require hardCapIco - hardCapPreIco - icoSoldTokens > 0
          else:
              if block.timestamp > icoStartTime:
                  if block.timestamp > preIcoStartTime:
                      if block.timestamp > preIcoFinishTime:
                          require block.timestamp < stor8
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp > preIcoStartTime:
                                  require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRatePreIco * maxInvestments / maxInvestments == exchangeRatePreIco
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require 0 >= _value + preIcoTokenHolders[address(_addr)]
                              else:
                                  require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRateIco * maxInvestments / maxInvestments == exchangeRateIco
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require 0 >= _value + stor20[address(_addr)]
                          else:
                              require block.timestamp < stor8
                              require not stor29
                              if block.timestamp > preIcoFinishTime:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                  else:
                      require block.timestamp < stor8
                      if block.timestamp <= preIcoStartTime:
                          require block.timestamp < stor8
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              if hardCapPreIco <= hardCapIco:
                                  if icoSoldTokens <= hardCapIco - hardCapPreIco:
                                      require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                                      if block.timestamp > preIcoStartTime:
                                          if _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if _value + stor20[address(_addr)] >= stor20[address(_addr)]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if icoSoldTokens <= hardCapIco:
                                  if preIcoSoldTokens <= hardCapIco - icoSoldTokens:
                                      require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                                      if block.timestamp > preIcoStartTime:
                                          if _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if _value + stor20[address(_addr)] >= stor20[address(_addr)]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      if block.timestamp <= preIcoFinishTime:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp > preIcoStartTime:
                                  require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRatePreIco * maxInvestments / maxInvestments == exchangeRatePreIco
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRateIco * maxInvestments / maxInvestments == exchangeRateIco
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              ('iszero', ('stor', ('name', 'maxInvestments', 2)))
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require block.timestamp < stor8
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              if hardCapPreIco <= hardCapIco:
                                  if icoSoldTokens <= hardCapIco - hardCapPreIco:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if icoSoldTokens <= hardCapIco:
                                  if preIcoSoldTokens <= hardCapIco - icoSoldTokens:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require block.timestamp < stor8
                      require not stor29
                      if block.timestamp > preIcoFinishTime:
                          require icoSoldTokens <= hardCapIco
                          require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                      else:
                          require hardCapPreIco <= hardCapIco
                          require icoSoldTokens <= hardCapIco - hardCapPreIco
                          require hardCapIco - hardCapPreIco - icoSoldTokens > 0
              else:
                  if block.timestamp > preIcoStartTime:
                      if block.timestamp > preIcoFinishTime:
                          require block.timestamp > icoStartTime
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp > preIcoStartTime:
                                  require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRatePreIco * maxInvestments / maxInvestments == exchangeRatePreIco
                                  else:
                                      require 0 >= _value + preIcoTokenHolders[address(_addr)]
                              else:
                                  require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRateIco * maxInvestments / maxInvestments == exchangeRateIco
                                  else:
                                      require 0 >= _value + stor20[address(_addr)]
                          else:
                              require block.timestamp > icoStartTime
                              require not stor29
                              if block.timestamp > preIcoFinishTime:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              else:
                                  require hardCapPreIco <= hardCapIco
                                  require icoSoldTokens <= hardCapIco - hardCapPreIco
                                  require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                  else:
                      require block.timestamp > icoStartTime
                      if block.timestamp <= preIcoStartTime:
                          require block.timestamp > icoStartTime
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              if hardCapPreIco <= hardCapIco:
                                  if icoSoldTokens <= hardCapIco - hardCapPreIco:
                                      require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                                      if block.timestamp > preIcoStartTime:
                                          if _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if _value + stor20[address(_addr)] >= stor20[address(_addr)]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if icoSoldTokens <= hardCapIco:
                                  if preIcoSoldTokens <= hardCapIco - icoSoldTokens:
                                      require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                                      if block.timestamp > preIcoStartTime:
                                          if _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if _value + stor20[address(_addr)] >= stor20[address(_addr)]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      if block.timestamp > preIcoFinishTime:
                          require block.timestamp > icoStartTime
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp > preIcoStartTime:
                                  require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRatePreIco * maxInvestments / maxInvestments == exchangeRatePreIco
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require 0 >= _value + preIcoTokenHolders[address(_addr)]
                              else:
                                  require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRateIco * maxInvestments / maxInvestments == exchangeRateIco
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require 0 >= _value + stor20[address(_addr)]
                          else:
                              require block.timestamp > icoStartTime
                              require not stor29
                              if block.timestamp > preIcoFinishTime:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
      else:
          if not stor9:
              if block.timestamp < preIcoFinishTime:
                  if block.timestamp > preIcoFinishTime:
                      require stor9
                      require not stor29
                      if block.timestamp <= preIcoFinishTime:
                          require hardCapPreIco <= hardCapIco
                          require icoSoldTokens <= hardCapIco - hardCapPreIco
                          require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                      else:
                          require icoSoldTokens <= hardCapIco
                          require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                          require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                  else:
                      require preIcoSoldTokens <= hardCapPreIco
                      if hardCapPreIco - preIcoSoldTokens > 0:
                          if block.timestamp < preIcoFinishTime:
                              require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                              if maxInvestments:
                                  require exchangeRatePreIco * maxInvestments / maxInvestments == exchangeRatePreIco
                                  require exchangeRatePreIco * maxInvestments >= _value + preIcoTokenHolders[address(_addr)]
                              else:
                                  require 0 >= _value + preIcoTokenHolders[address(_addr)]
                          else:
                              require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                              if maxInvestments:
                                  require exchangeRateIco * maxInvestments / maxInvestments == exchangeRateIco
                                  require exchangeRateIco * maxInvestments >= _value + stor20[address(_addr)]
                              else:
                                  require 0 >= _value + stor20[address(_addr)]
                      else:
                          require stor9
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
              else:
                  require stor9
                  if block.timestamp >= preIcoFinishTime:
                      require stor9
                      require not stor29
                      if block.timestamp > preIcoFinishTime:
                          require icoSoldTokens <= hardCapIco
                          require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                          require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                          if block.timestamp < preIcoFinishTime:
                              if _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if _value + stor20[address(_addr)] >= stor20[address(_addr)]:
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require hardCapPreIco <= hardCapIco
                      require icoSoldTokens <= hardCapIco - hardCapPreIco
                      require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                      if block.timestamp < preIcoFinishTime:
                          require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                      else:
                          require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                  else:
                      if block.timestamp > preIcoFinishTime:
                          require stor9
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp < preIcoFinishTime:
                                  require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRatePreIco * maxInvestments / maxInvestments == exchangeRatePreIco
                                  else:
                                      require 0 >= _value + preIcoTokenHolders[address(_addr)]
                              else:
                                  require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRateIco * maxInvestments / maxInvestments == exchangeRateIco
                                  else:
                                      require 0 >= _value + stor20[address(_addr)]
                          else:
                              require stor9
                              require not stor29
                              if block.timestamp > preIcoFinishTime:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              else:
                                  require hardCapPreIco <= hardCapIco
                                  require icoSoldTokens <= hardCapIco - hardCapPreIco
                                  require hardCapIco - hardCapPreIco - icoSoldTokens > 0
          else:
              if block.timestamp > icoStartTime:
                  if block.timestamp < preIcoFinishTime:
                      if block.timestamp > preIcoFinishTime:
                          require block.timestamp < stor8
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp < preIcoFinishTime:
                                  require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRatePreIco * maxInvestments / maxInvestments == exchangeRatePreIco
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require 0 >= _value + preIcoTokenHolders[address(_addr)]
                              else:
                                  require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRateIco * maxInvestments / maxInvestments == exchangeRateIco
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require 0 >= _value + stor20[address(_addr)]
                          else:
                              require block.timestamp < stor8
                              require not stor29
                              if block.timestamp > preIcoFinishTime:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                  else:
                      require block.timestamp < stor8
                      if block.timestamp >= preIcoFinishTime:
                          require block.timestamp < stor8
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              if hardCapPreIco <= hardCapIco:
                                  if icoSoldTokens <= hardCapIco - hardCapPreIco:
                                      require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                                      if block.timestamp < preIcoFinishTime:
                                          if _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if _value + stor20[address(_addr)] >= stor20[address(_addr)]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if icoSoldTokens <= hardCapIco:
                                  if preIcoSoldTokens <= hardCapIco - icoSoldTokens:
                                      require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                                      if block.timestamp < preIcoFinishTime:
                                          if _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if _value + stor20[address(_addr)] >= stor20[address(_addr)]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      if block.timestamp <= preIcoFinishTime:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp < preIcoFinishTime:
                                  require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRatePreIco * maxInvestments / maxInvestments == exchangeRatePreIco
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              else:
                                  require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRateIco * maxInvestments / maxInvestments == exchangeRateIco
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              ('iszero', ('stor', ('name', 'maxInvestments', 2)))
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          require block.timestamp < stor8
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              if hardCapPreIco <= hardCapIco:
                                  if icoSoldTokens <= hardCapIco - hardCapPreIco:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if icoSoldTokens <= hardCapIco:
                                  if preIcoSoldTokens <= hardCapIco - icoSoldTokens:
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      require block.timestamp < stor8
                      require not stor29
                      if block.timestamp > preIcoFinishTime:
                          require icoSoldTokens <= hardCapIco
                          require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                      else:
                          require hardCapPreIco <= hardCapIco
                          require icoSoldTokens <= hardCapIco - hardCapPreIco
                          require hardCapIco - hardCapPreIco - icoSoldTokens > 0
              else:
                  if block.timestamp < preIcoFinishTime:
                      if block.timestamp > preIcoFinishTime:
                          require block.timestamp > icoStartTime
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp < preIcoFinishTime:
                                  require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRatePreIco * maxInvestments / maxInvestments == exchangeRatePreIco
                                  else:
                                      require 0 >= _value + preIcoTokenHolders[address(_addr)]
                              else:
                                  require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRateIco * maxInvestments / maxInvestments == exchangeRateIco
                                  else:
                                      require 0 >= _value + stor20[address(_addr)]
                          else:
                              require block.timestamp > icoStartTime
                              require not stor29
                              if block.timestamp > preIcoFinishTime:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              else:
                                  require hardCapPreIco <= hardCapIco
                                  require icoSoldTokens <= hardCapIco - hardCapPreIco
                                  require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                  else:
                      require block.timestamp > icoStartTime
                      if block.timestamp >= preIcoFinishTime:
                          require block.timestamp > icoStartTime
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              if hardCapPreIco <= hardCapIco:
                                  if icoSoldTokens <= hardCapIco - hardCapPreIco:
                                      require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                                      if block.timestamp < preIcoFinishTime:
                                          if _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if _value + stor20[address(_addr)] >= stor20[address(_addr)]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          else:
                              if icoSoldTokens <= hardCapIco:
                                  if preIcoSoldTokens <= hardCapIco - icoSoldTokens:
                                      require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                                      if block.timestamp < preIcoFinishTime:
                                          if _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                      else:
                                          if _value + stor20[address(_addr)] >= stor20[address(_addr)]:
                                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          revert
                      if block.timestamp > preIcoFinishTime:
                          require block.timestamp > icoStartTime
                          require not stor29
                          if block.timestamp <= preIcoFinishTime:
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
                              require hardCapIco - hardCapPreIco - icoSoldTokens > 0
                          else:
                              require icoSoldTokens <= hardCapIco
                              require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                              require hardCapIco - icoSoldTokens - preIcoSoldTokens > 0
                      else:
                          require preIcoSoldTokens <= hardCapPreIco
                          if hardCapPreIco - preIcoSoldTokens > 0:
                              if block.timestamp < preIcoFinishTime:
                                  require _value + preIcoTokenHolders[address(_addr)] >= preIcoTokenHolders[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRatePreIco * maxInvestments / maxInvestments == exchangeRatePreIco
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require 0 >= _value + preIcoTokenHolders[address(_addr)]
                              else:
                                  require _value + stor20[address(_addr)] >= stor20[address(_addr)]
                                  if maxInvestments:
                                      require exchangeRateIco * maxInvestments / maxInvestments == exchangeRateIco
                                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                                  require 0 >= _value + stor20[address(_addr)]
                          else:
                              require block.timestamp > icoStartTime
                              require not stor29
                              if block.timestamp > preIcoFinishTime:
                                  require icoSoldTokens <= hardCapIco
                                  require preIcoSoldTokens <= hardCapIco - icoSoldTokens
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require hardCapPreIco <= hardCapIco
                              require icoSoldTokens <= hardCapIco - hardCapPreIco
  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)


