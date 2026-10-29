# Palkeoramix decompiler. 

def storage:
  stor0 is address at storage 0
  stor1 is address at storage 1
  tickets is uint256 at storage 2
  round is uint256 at storage 3
  status is array of struct at storage 4
  lastWiningTicketNumber is uint256 at storage 5
  lastWinnerAddress is address at storage 6
  stor7 is address at storage 7
  stor8 is address at storage 8
  stor9 is address at storage 9
  stor10 is address at storage 10
  stor11 is address at storage 11
  stor12 is uint32 at storage 12
  stor12 is uint256 at storage 12 offset 32
  stor12 is uint256 at storage 12
  stor13 is uint8 at storage 13

def round(): # not payable
  return round

def status(): # not payable
  return status[0 len status.length].field_0

def tickets(): # not payable
  return tickets

def lastWiningTicketNumber(): # not payable
  return lastWiningTicketNumber

def lastWinner(): # not payable
  return lastWinnerAddress

#
#  Regular functions
#

def buyTickets() payable: 
  require bool(stor13) != 1
  stor13 = 1
  if 10^16 != call.value:
      stor13 = 0
      mem[96] = uint256(status.field_0)
      idx = 96
      s = 0
      while status.length + 96 > idx + 32:
          mem[idx + 32] = status[s].field_256
          idx = idx + 32
          s = s + 1
          continue 
      require sha3(mem[96 len status.length]) == sha3('Shutdown')
      selfdestruct(stor0)
  if tickets == 5:
      tickets--
      stor7 = caller
  else:
      if tickets == 4:
          tickets--
          stor8 = caller
          call stor1 with:
             value 5 * 10^15 wei
               gas 0 wei
          require ext_call.success
      else:
          if tickets == 3:
              tickets--
              stor9 = caller
          else:
              if tickets == 2:
                  tickets--
                  stor10 = caller
              else:
                  if tickets == 1:
                      stor11 = caller
                      tickets = 5
                      round++
                      uint256(stor12.field_0) = (block.hash(block.number - uint256(stor12.field_0)) % 2000) + 1
                      lastWiningTicketNumber = (block.hash(block.number - uint256(stor12.field_0)) % 5) + 1
                      if (block.hash(block.number - uint256(stor12.field_0)) % 5) + 1 == 1:
                          call stor7 with:
                             value 125 * 10^11 * 3600 wei
                               gas 0 wei
                          require ext_call.success
                          lastWinnerAddress = stor7
                      else:
                          if (block.hash(block.number - uint256(stor12.field_0)) % 5) + 1 == 2:
                              call stor8 with:
                                 value 125 * 10^11 * 3600 wei
                                   gas 0 wei
                              require ext_call.success
                              lastWinnerAddress = stor8
                          else:
                              if (block.hash(block.number - uint256(stor12.field_0)) % 5) + 1 == 3:
                                  call stor9 with:
                                     value 125 * 10^11 * 3600 wei
                                       gas 0 wei
                                  require ext_call.success
                                  lastWinnerAddress = stor9
                              else:
                                  if (block.hash(block.number - uint256(stor12.field_0)) % 5) + 1 == 4:
                                      call stor10 with:
                                         value 125 * 10^11 * 3600 wei
                                           gas 0 wei
                                      require ext_call.success
                                      lastWinnerAddress = stor10
                                  else:
                                      if (block.hash(block.number - uint256(stor12.field_0)) % 5) + 1 == 5:
                                          call stor11 with:
                                             value 125 * 10^11 * 3600 wei
                                               gas 0 wei
                                          require ext_call.success
                                          lastWinnerAddress = stor11
  stor13 = 0

def _fallback(?) payable: # default function
  require bool(stor13) != 1
  stor13 = 1
  if 10^16 != call.value:
      stor13 = 0
      mem[96] = uint256(status.field_0)
      idx = 96
      s = 0
      while status.length + 96 > idx + 32:
          mem[idx + 32] = status[s].field_256
          idx = idx + 32
          s = s + 1
          continue 
      require sha3(mem[96 len status.length]) == sha3('Shutdown')
      selfdestruct(stor0)
  if tickets == 5:
      tickets--
      stor7 = caller
  else:
      if tickets == 4:
          tickets--
          stor8 = caller
          call stor1 with:
             value 5 * 10^15 wei
               gas 0 wei
          require ext_call.success
      else:
          if tickets == 3:
              tickets--
              stor9 = caller
          else:
              if tickets == 2:
                  tickets--
                  stor10 = caller
              else:
                  if tickets == 1:
                      stor11 = caller
                      tickets = 5
                      round++
                      uint256(stor12.field_0) = (block.hash(block.number - uint256(stor12.field_0)) % 2000) + 1
                      lastWiningTicketNumber = (block.hash(block.number - uint256(stor12.field_0)) % 5) + 1
                      if (block.hash(block.number - uint256(stor12.field_0)) % 5) + 1 == 1:
                          call stor7 with:
                             value 125 * 10^11 * 3600 wei
                               gas 0 wei
                          require ext_call.success
                          lastWinnerAddress = stor7
                      else:
                          if (block.hash(block.number - uint256(stor12.field_0)) % 5) + 1 == 2:
                              call stor8 with:
                                 value 125 * 10^11 * 3600 wei
                                   gas 0 wei
                              require ext_call.success
                              lastWinnerAddress = stor8
                          else:
                              if (block.hash(block.number - uint256(stor12.field_0)) % 5) + 1 == 3:
                                  call stor9 with:
                                     value 125 * 10^11 * 3600 wei
                                       gas 0 wei
                                  require ext_call.success
                                  lastWinnerAddress = stor9
                              else:
                                  if (block.hash(block.number - uint256(stor12.field_0)) % 5) + 1 == 4:
                                      call stor10 with:
                                         value 125 * 10^11 * 3600 wei
                                           gas 0 wei
                                      require ext_call.success
                                      lastWinnerAddress = stor10
                                  else:
                                      if (block.hash(block.number - uint256(stor12.field_0)) % 5) + 1 == 5:
                                          call stor11 with:
                                             value 125 * 10^11 * 3600 wei
                                               gas 0 wei
                                          require ext_call.success
                                          lastWinnerAddress = stor11
  stor13 = 0

def changeStatus(string w): # not payable
  require caller == stor0
  status[].field_0 = Array(len=w.length, data=w[all])

def changeSeed(uint32 n): # not payable
  require caller == stor0
  uint32(stor12.field_0) = n
  Mask(224, 0, stor12.field_32) = 0
  uint256(stor12.field_0) = (block.hash(block.number - uint256(stor12.field_0)) % 2000) + 1


