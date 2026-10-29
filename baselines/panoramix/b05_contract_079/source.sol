# Palkeoramix decompiler. 

def storage:
  m_Owner is address at storage 0
  partnerAddress is address at storage 1
  gladiatorPower is mapping of uint256 at storage 2
  gladiatorToCooldown is mapping of uint256 at storage 3
  gladiatorToQueuePosition is mapping of uint256 at storage 4
  stor5 is mapping of uint8 at storage 5
  stor6 is uint256 at storage 6 offset 2
  m_OwnerFees is uint256 at storage 6
  initGameAt is uint256 at storage 7
  kingGladiatorAddress is address at storage 8
  kingGladiatorFounderAddress is address at storage 9
  oraclizeContractAddress is address at storage 10
  queue is array of address at storage 11
  stor12 is uint8 at storage 12

def getGladiatorPower(address gladiator): # not payable
  return gladiatorPower[address(gladiator)]

def gladiatorToPower(address _param1): # not payable
  return gladiatorPower[_param1]

def initGameAt(): # not payable
  return initGameAt

def kingGladiator(): # not payable
  return kingGladiatorAddress

def kingGladiatorFounder(): # not payable
  return kingGladiatorFounderAddress

def oraclizeContract(): # not payable
  return oraclizeContractAddress

def getQueueLenght(): # not payable
  return queue.length

def partner(): # not payable
  return partnerAddress

def gladiatorToQueuePosition(address _param1): # not payable
  return gladiatorToQueuePosition[_param1]

def m_Owner(): # not payable
  return m_Owner

def m_OwnerFees(): # not payable
  return m_OwnerFees

def gladiatorToCooldown(address _param1): # not payable
  return gladiatorToCooldown[_param1]

def queue(uint256 proposalId): # not payable
  require proposalId < queue.length
  return address(queue[proposalId])

def trustedContracts(address _param1): # not payable
  return bool(stor5[_param1])

def getGladiatorCooldown(address gladiator): # not payable
  return gladiatorToCooldown[address(gladiator)]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def setPartner(address newPartner): # not payable
  if m_Owner != caller:
      require stor5[caller]
  partnerAddress = newPartner

def setOraclize(address contract_oraclize): # not payable
  if m_Owner != caller:
      require stor5[caller]
  require not stor12
  oraclizeContractAddress = contract_oraclize
  stor12 = 1

def ChangeAddressTrust(address contract_address, bool trust_flag): # not payable
  if m_Owner != caller:
      require stor5[caller]
  require contract_address != caller
  stor5[address(contract_address)] = uint8(trust_flag)

def joinArena() payable: 
  require call.value >= 10^16
  require gladiatorToCooldown[caller] != 9999999999999
  if queue.length > gladiatorToQueuePosition[caller]:
      require gladiatorToQueuePosition[caller] < queue.length
      if address(queue[stor4[caller]]) == caller:
          gladiatorPower[caller] += call.value
          if gladiatorPower[caller] > gladiatorPower[stor9]:
              if block.timestamp < initGameAt:
                  kingGladiatorFounderAddress = caller
                  return 0
              else:
                  return 0
          else:
              return 0
  gladiatorToCooldown[caller] = block.timestamp + (24 * 3600)
  queue.length++
  if not queue.length <= queue.length + 1:
      idx = queue.length + 1
      while queue.length > idx:
          uint256(queue[idx]) = 0
          idx = idx + 1
          continue 
  address(queue[queue.length]) = caller
  gladiatorToQueuePosition[caller] = queue.length - 1
  gladiatorPower[caller] += call.value
  if gladiatorPower[caller] > gladiatorPower[stor9]:
      if block.timestamp < initGameAt:
          kingGladiatorFounderAddress = caller
  return 1

def removeOrc(address _gladiator): # not payable
  require caller == oraclizeContractAddress
  if queue.length > gladiatorToQueuePosition[address(_gladiator)]:
      require gladiatorToQueuePosition[address(_gladiator)] < queue.length
      if address(queue[stor4[address(_gladiator)]]) == _gladiator:
          require queue.length - 1 < queue.length
          require gladiatorToQueuePosition[address(_gladiator)] < queue.length
          address(queue[stor4[address(_gladiator)]]) = address(queue[queue.length])
          require queue.length - 1 < queue.length
          gladiatorToQueuePosition[address(stor11[stor11.length])] = gladiatorToQueuePosition[address(_gladiator)]
          gladiatorToCooldown[address(_gladiator)] = 9999999999999
          address(queue[queue.length]) = 0
          queue.length--
          if not queue.length <= queue.length - 1:
              idx = queue.length - 1
              while queue.length > idx:
                  uint256(queue[idx]) = 0
                  idx = idx + 1
                  continue 

def withdraw(uint256 amount): # not payable
  if caller == m_Owner:
      require stor6 <= m_OwnerFees
      if not m_OwnerFees - stor6:
          m_OwnerFees = 0
          require 0 <= m_OwnerFees
          require stor6 <= m_OwnerFees
          call m_Owner with:
             value m_OwnerFees - stor6 wei
               gas 2300 * is_zero(value) wei
          require ext_call.success
          call partnerAddress with:
               gas 2300 wei
      else:
          require m_OwnerFees - stor6
          require (15 * m_OwnerFees) - (15 * stor6) / m_OwnerFees - stor6 == 15
          m_OwnerFees = 0
          require (15 * m_OwnerFees) - (15 * stor6) / 100 <= m_OwnerFees
          require stor6 <= m_OwnerFees - ((15 * m_OwnerFees) - (15 * stor6) / 100)
          call m_Owner with:
             value m_OwnerFees - ((15 * m_OwnerFees) - (15 * stor6) / 100) - stor6 wei
               gas 2300 * is_zero(value) wei
          require ext_call.success
          call partnerAddress with:
             value (15 * m_OwnerFees) - (15 * stor6) / 100 wei
               gas 2300 * is_zero(value) wei
      call kingGladiatorFounderAddress with:
         value stor6 wei
           gas 2300 * is_zero(value) wei
  else:
      if caller == partnerAddress:
          require stor6 <= m_OwnerFees
          if not m_OwnerFees - stor6:
              m_OwnerFees = 0
              require 0 <= m_OwnerFees
              require stor6 <= m_OwnerFees
              call m_Owner with:
                 value m_OwnerFees - stor6 wei
                   gas 2300 * is_zero(value) wei
              require ext_call.success
              call partnerAddress with:
                   gas 2300 wei
          else:
              require m_OwnerFees - stor6
              require (15 * m_OwnerFees) - (15 * stor6) / m_OwnerFees - stor6 == 15
              m_OwnerFees = 0
              require (15 * m_OwnerFees) - (15 * stor6) / 100 <= m_OwnerFees
              require stor6 <= m_OwnerFees - ((15 * m_OwnerFees) - (15 * stor6) / 100)
              call m_Owner with:
                 value m_OwnerFees - ((15 * m_OwnerFees) - (15 * stor6) / 100) - stor6 wei
                   gas 2300 * is_zero(value) wei
              require ext_call.success
              call partnerAddress with:
                 value (15 * m_OwnerFees) - (15 * stor6) / 100 wei
                   gas 2300 * is_zero(value) wei
          call kingGladiatorFounderAddress with:
             value stor6 wei
               gas 2300 * is_zero(value) wei
      else:
          if gladiatorToCooldown[caller] >= block.timestamp:
              return 0
          if gladiatorPower[caller] < amount:
              return 0
          require amount <= gladiatorPower[caller]
          gladiatorPower[caller] -= amount
          if gladiatorPower[caller] < 10^16:
              if queue.length > gladiatorToQueuePosition[caller]:
                  require gladiatorToQueuePosition[caller] < queue.length
                  if address(queue[stor4[caller]]) == caller:
                      require queue.length - 1 < queue.length
                      require gladiatorToQueuePosition[caller] < queue.length
                      address(queue[stor4[caller]]) = address(queue[queue.length])
                      require queue.length - 1 < queue.length
                      gladiatorToQueuePosition[address(stor11[stor11.length])] = gladiatorToQueuePosition[caller]
                      gladiatorToCooldown[caller] = 9999999999999
                      address(queue[queue.length]) = 0
                      queue.length--
                      if not queue.length <= queue.length - 1:
                          idx = queue.length - 1
                          while queue.length > idx:
                              uint256(queue[idx]) = 0
                              idx = idx + 1
                              continue 
          require amount
          call caller with:
             value amount wei
               gas 2300 * is_zero(value) wei
          require ext_call.success
  return 1

def fight(address gladiator1, string _result): # not payable
  mem[128 len _result.length] = _result[all]
  require caller == oraclizeContractAddress
  if not queue.length:
      gladiatorToCooldown[address(gladiator1)] = block.timestamp + (24 * 3600)
      queue.length++
      if not queue.length <= queue.length + 1:
          idx = queue.length + 1
          while queue.length > idx:
              uint256(queue[idx]) = 0
              idx = idx + 1
              continue 
      address(queue[queue.length]) = gladiator1
      gladiatorToQueuePosition[address(gladiator1)] = queue.length - 1
      kingGladiatorAddress = gladiator1
  else:
      mem[ceil32(_result.length) + 128 len floor32(_result.length)] = call.data[_result + 36 len floor32(_result.length)]
      mem[ceil32(_result.length) + floor32(_result.length) + -(_result.length % 32) + 160 len _result.length % 32] = mem[-(_result.length % 32) + floor32(_result.length) + 160 len _result.length % 32]
      _143 = sha3(call.data[_result + 36 len floor32(_result.length)], mem[ceil32(_result.length) + floor32(_result.length) + 128 len _result.length % 32])
      require queue.length
      mem[ceil32(_result.length) + 128 len floor32(_result.length)] = call.data[_result + 36 len floor32(_result.length)]
      mem[ceil32(_result.length) + floor32(_result.length) + -(_result.length % 32) + 160 len _result.length % 32] = mem[-(_result.length % 32) + floor32(_result.length) + 160 len _result.length % 32]
      _275 = sha3(call.data[_result + 36 len floor32(_result.length)], mem[ceil32(_result.length) + floor32(_result.length) + 128 len _result.length % 32])
      require _143 % queue.length < queue.length
      require gladiatorPower[address(gladiator1)] >= 10^16
      require gladiator1 != address(queue[_143 % queue.length])
      require gladiatorPower[address(gladiator1)] + gladiatorPower[address(stor11[_143 % stor11.length])] >= gladiatorPower[address(gladiator1)]
      require gladiatorPower[address(gladiator1)] + gladiatorPower[address(stor11[_143 % stor11.length])]
      if 1000 * gladiatorPower[address(gladiator1)] / gladiatorPower[address(gladiator1)] + gladiatorPower[address(stor11[_143 % stor11.length])] > 958:
          mem[ceil32(_result.length) + 128] = sha3(call.data[_result + 36 len floor32(_result.length)], mem[ceil32(_result.length) + floor32(_result.length) + 128 len _result.length % 32]) % 1000
          log fightEvent(
                address g1=mem[ceil32(_result.length) + 128],
                address g2=gladiatorPower[address(gladiator1)] + gladiatorPower[address(stor11[_143 % stor11.length])],
                uint256 random=gladiatorPower[address(gladiator1)],
                uint256 fightPower=gladiator1,
                uint256 g1Power=address(queue[_143 % queue.length]))
          if _275 % 1000 > 998:
              if not gladiatorPower[address(gladiator1)]:
                  require 0 <= gladiatorPower[address(gladiator1)]
                  require gladiatorPower[address(stor11[_143 % stor11.length])] + gladiatorPower[address(gladiator1)] >= gladiatorPower[address(stor11[_143 % stor11.length])]
                  gladiatorPower[address(stor11[_143 % stor11.length])] += gladiatorPower[address(gladiator1)]
                  gladiatorPower[address(gladiator1)] = 0
                  gladiatorToCooldown[address(gladiator1)] = 0
                  if gladiatorPower[address(stor11[_143 % stor11.length])] > gladiatorPower[stor8]:
                      kingGladiatorAddress = address(queue[_143 % queue.length])
                  call kingGladiatorAddress with:
                       gas 2300 wei
                  require ext_call.success
                  require m_OwnerFees >= m_OwnerFees
                  stop
              require gladiatorPower[address(gladiator1)]
              require 5 * gladiatorPower[address(gladiator1)] / gladiatorPower[address(gladiator1)] == 5
              require 5 * gladiatorPower[address(gladiator1)] / 100 <= gladiatorPower[address(gladiator1)]
              require gladiatorPower[address(stor11[_143 % stor11.length])] + gladiatorPower[address(gladiator1)] - (5 * gladiatorPower[address(gladiator1)] / 100) >= gladiatorPower[address(stor11[_143 % stor11.length])]
              gladiatorPower[address(stor11[_143 % stor11.length])] = gladiatorPower[address(stor11[_143 % stor11.length])] + gladiatorPower[address(gladiator1)] - (5 * gladiatorPower[address(gladiator1)] / 100)
              gladiatorPower[address(gladiator1)] = 0
              gladiatorToCooldown[address(gladiator1)] = 0
              if gladiatorPower[address(stor11[_143 % stor11.length])] > gladiatorPower[stor8]:
                  kingGladiatorAddress = address(queue[_143 % queue.length])
              call kingGladiatorAddress with:
                 value 5 * gladiatorPower[address(gladiator1)] / 100 / 5 wei
                   gas 2300 * is_zero(value) wei
              require ext_call.success
              require 5 * gladiatorPower[address(gladiator1)] / 100 / 5 <= 5 * gladiatorPower[address(gladiator1)] / 100
              require m_OwnerFees + (5 * gladiatorPower[address(gladiator1)] / 100) - (5 * gladiatorPower[address(gladiator1)] / 100 / 5) >= m_OwnerFees
              m_OwnerFees = m_OwnerFees + (5 * gladiatorPower[address(gladiator1)] / 100) - (5 * gladiatorPower[address(gladiator1)] / 100 / 5)
          else:
              if not gladiatorPower[address(stor11[_143 % stor11.length])]:
                  require 0 <= gladiatorPower[address(stor11[_143 % stor11.length])]
                  require gladiatorPower[address(gladiator1)] + gladiatorPower[address(stor11[_143 % stor11.length])] >= gladiatorPower[address(gladiator1)]
                  gladiatorPower[address(gladiator1)] += gladiatorPower[address(stor11[_143 % stor11.length])]
                  require gladiatorToQueuePosition[address(stor11[_143 % stor11.length])] < queue.length
                  address(queue[stor4[address(queue[_143 % queue.length])]]) = gladiator1
                  gladiatorToQueuePosition[address(gladiator1)] = gladiatorToQueuePosition[address(stor11[_143 % stor11.length])]
                  gladiatorPower[address(stor11[_143 % stor11.length])] = 0
                  gladiatorToCooldown[address(gladiator1)] = block.timestamp + (24 * 3600)
                  if gladiatorPower[address(gladiator1)] > gladiatorPower[stor8]:
                      kingGladiatorAddress = gladiator1
                  call kingGladiatorAddress with:
                       gas 2300 wei
                  require ext_call.success
                  require m_OwnerFees >= m_OwnerFees
                  stop
              require gladiatorPower[address(stor11[_143 % stor11.length])]
              require 5 * gladiatorPower[address(stor11[_143 % stor11.length])] / gladiatorPower[address(stor11[_143 % stor11.length])] == 5
              require 5 * gladiatorPower[address(stor11[_143 % stor11.length])] / 100 <= gladiatorPower[address(stor11[_143 % stor11.length])]
              require gladiatorPower[address(gladiator1)] + gladiatorPower[address(stor11[_143 % stor11.length])] - (5 * gladiatorPower[address(stor11[_143 % stor11.length])] / 100) >= gladiatorPower[address(gladiator1)]
              gladiatorPower[address(gladiator1)] = gladiatorPower[address(gladiator1)] + gladiatorPower[address(stor11[_143 % stor11.length])] - (5 * gladiatorPower[address(stor11[_143 % stor11.length])] / 100)
              require gladiatorToQueuePosition[address(stor11[_143 % stor11.length])] < queue.length
              address(queue[stor4[address(queue[_143 % queue.length])]]) = gladiator1
              gladiatorToQueuePosition[address(gladiator1)] = gladiatorToQueuePosition[address(stor11[_143 % stor11.length])]
              gladiatorPower[address(stor11[_143 % stor11.length])] = 0
              gladiatorToCooldown[address(gladiator1)] = block.timestamp + (24 * 3600)
              if gladiatorPower[address(gladiator1)] > gladiatorPower[stor8]:
                  kingGladiatorAddress = gladiator1
              call kingGladiatorAddress with:
                 value 5 * gladiatorPower[address(stor11[_143 % stor11.length])] / 100 / 5 wei
                   gas 2300 * is_zero(value) wei
              require ext_call.success
              require 5 * gladiatorPower[address(stor11[_143 % stor11.length])] / 100 / 5 <= 5 * gladiatorPower[address(stor11[_143 % stor11.length])] / 100
              require m_OwnerFees + (5 * gladiatorPower[address(stor11[_143 % stor11.length])] / 100) - (5 * gladiatorPower[address(stor11[_143 % stor11.length])] / 100 / 5) >= m_OwnerFees
              m_OwnerFees = m_OwnerFees + (5 * gladiatorPower[address(stor11[_143 % stor11.length])] / 100) - (5 * gladiatorPower[address(stor11[_143 % stor11.length])] / 100 / 5)
      else:
          require (1000 * gladiatorPower[address(gladiator1)] / gladiatorPower[address(gladiator1)] + gladiatorPower[address(stor11[_143 % stor11.length])]) + 40 >= 1000 * gladiatorPower[address(gladiator1)] / gladiatorPower[address(gladiator1)] + gladiatorPower[address(stor11[_143 % stor11.length])]
          mem[ceil32(_result.length) + 128] = sha3(call.data[_result + 36 len floor32(_result.length)], mem[ceil32(_result.length) + floor32(_result.length) + 128 len _result.length % 32]) % 1000
          log fightEvent(
                address g1=mem[ceil32(_result.length) + 128],
                address g2=gladiatorPower[address(gladiator1)] + gladiatorPower[address(stor11[_143 % stor11.length])],
                uint256 random=gladiatorPower[address(gladiator1)],
                uint256 fightPower=gladiator1,
                uint256 g1Power=address(queue[_143 % queue.length]))
          if _275 % 1000 > (1000 * gladiatorPower[address(gladiator1)] / gladiatorPower[address(gladiator1)] + gladiatorPower[address(stor11[_143 % stor11.length])]) + 40:
              if not gladiatorPower[address(gladiator1)]:
                  require 0 <= gladiatorPower[address(gladiator1)]
                  require gladiatorPower[address(stor11[_143 % stor11.length])] + gladiatorPower[address(gladiator1)] >= gladiatorPower[address(stor11[_143 % stor11.length])]
                  gladiatorPower[address(stor11[_143 % stor11.length])] += gladiatorPower[address(gladiator1)]
                  gladiatorPower[address(gladiator1)] = 0
                  gladiatorToCooldown[address(gladiator1)] = 0
                  if gladiatorPower[address(stor11[_143 % stor11.length])] > gladiatorPower[stor8]:
                      kingGladiatorAddress = address(queue[_143 % queue.length])
                  call kingGladiatorAddress with:
                       gas 2300 wei
                  require ext_call.success
                  require m_OwnerFees >= m_OwnerFees
                  stop
              require gladiatorPower[address(gladiator1)]
              require 5 * gladiatorPower[address(gladiator1)] / gladiatorPower[address(gladiator1)] == 5
              require 5 * gladiatorPower[address(gladiator1)] / 100 <= gladiatorPower[address(gladiator1)]
              require gladiatorPower[address(stor11[_143 % stor11.length])] + gladiatorPower[address(gladiator1)] - (5 * gladiatorPower[address(gladiator1)] / 100) >= gladiatorPower[address(stor11[_143 % stor11.length])]
              gladiatorPower[address(stor11[_143 % stor11.length])] = gladiatorPower[address(stor11[_143 % stor11.length])] + gladiatorPower[address(gladiator1)] - (5 * gladiatorPower[address(gladiator1)] / 100)
              gladiatorPower[address(gladiator1)] = 0
              gladiatorToCooldown[address(gladiator1)] = 0
              if gladiatorPower[address(stor11[_143 % stor11.length])] > gladiatorPower[stor8]:
                  kingGladiatorAddress = address(queue[_143 % queue.length])
              call kingGladiatorAddress with:
                 value 5 * gladiatorPower[address(gladiator1)] / 100 / 5 wei
                   gas 2300 * is_zero(value) wei
              require ext_call.success
              require 5 * gladiatorPower[address(gladiator1)] / 100 / 5 <= 5 * gladiatorPower[address(gladiator1)] / 100
              require m_OwnerFees + (5 * gladiatorPower[address(gladiator1)] / 100) - (5 * gladiatorPower[address(gladiator1)] / 100 / 5) >= m_OwnerFees
              m_OwnerFees = m_OwnerFees + (5 * gladiatorPower[address(gladiator1)] / 100) - (5 * gladiatorPower[address(gladiator1)] / 100 / 5)
          else:
              if not gladiatorPower[address(stor11[_143 % stor11.length])]:
                  require 0 <= gladiatorPower[address(stor11[_143 % stor11.length])]
                  require gladiatorPower[address(gladiator1)] + gladiatorPower[address(stor11[_143 % stor11.length])] >= gladiatorPower[address(gladiator1)]
                  gladiatorPower[address(gladiator1)] += gladiatorPower[address(stor11[_143 % stor11.length])]
                  require gladiatorToQueuePosition[address(stor11[_143 % stor11.length])] < queue.length
                  address(queue[stor4[address(queue[_143 % queue.length])]]) = gladiator1
                  gladiatorToQueuePosition[address(gladiator1)] = gladiatorToQueuePosition[address(stor11[_143 % stor11.length])]
                  gladiatorPower[address(stor11[_143 % stor11.length])] = 0
                  gladiatorToCooldown[address(gladiator1)] = block.timestamp + (24 * 3600)
                  if gladiatorPower[address(gladiator1)] > gladiatorPower[stor8]:
                      kingGladiatorAddress = gladiator1
                  call kingGladiatorAddress with:
                       gas 2300 wei
                  require ext_call.success
                  require m_OwnerFees >= m_OwnerFees
                  stop
              require gladiatorPower[address(stor11[_143 % stor11.length])]
              require 5 * gladiatorPower[address(stor11[_143 % stor11.length])] / gladiatorPower[address(stor11[_143 % stor11.length])] == 5
              require 5 * gladiatorPower[address(stor11[_143 % stor11.length])] / 100 <= gladiatorPower[address(stor11[_143 % stor11.length])]
              require gladiatorPower[address(gladiator1)] + gladiatorPower[address(stor11[_143 % stor11.length])] - (5 * gladiatorPower[address(stor11[_143 % stor11.length])] / 100) >= gladiatorPower[address(gladiator1)]
              gladiatorPower[address(gladiator1)] = gladiatorPower[address(gladiator1)] + gladiatorPower[address(stor11[_143 % stor11.length])] - (5 * gladiatorPower[address(stor11[_143 % stor11.length])] / 100)
              require gladiatorToQueuePosition[address(stor11[_143 % stor11.length])] < queue.length
              address(queue[stor4[address(queue[_143 % queue.length])]]) = gladiator1
              gladiatorToQueuePosition[address(gladiator1)] = gladiatorToQueuePosition[address(stor11[_143 % stor11.length])]
              gladiatorPower[address(stor11[_143 % stor11.length])] = 0
              gladiatorToCooldown[address(gladiator1)] = block.timestamp + (24 * 3600)
              if gladiatorPower[address(gladiator1)] > gladiatorPower[stor8]:
                  kingGladiatorAddress = gladiator1
              call kingGladiatorAddress with:
                 value 5 * gladiatorPower[address(stor11[_143 % stor11.length])] / 100 / 5 wei
                   gas 2300 * is_zero(value) wei
              require ext_call.success
              require 5 * gladiatorPower[address(stor11[_143 % stor11.length])] / 100 / 5 <= 5 * gladiatorPower[address(stor11[_143 % stor11.length])] / 100
              require m_OwnerFees + (5 * gladiatorPower[address(stor11[_143 % stor11.length])] / 100) - (5 * gladiatorPower[address(stor11[_143 % stor11.length])] / 100 / 5) >= m_OwnerFees
              m_OwnerFees = m_OwnerFees + (5 * gladiatorPower[address(stor11[_143 % stor11.length])] / 100) - (5 * gladiatorPower[address(stor11[_143 % stor11.length])] / 100 / 5)


