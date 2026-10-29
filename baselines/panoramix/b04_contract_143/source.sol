# Palkeoramix decompiler. 

const checkContractBalance = eth.balance(this.address)

def storage:
  stor0 is address at storage 0
  stor1 is address at storage 1
  stor2 is uint256 at storage 2

#
#  Regular functions
#

def kill(): # not payable
  require caller == stor0
  selfdestruct(stor0)

def _fallback(?): # not payable, default function
  revert

def collect(uint256 amount): # not payable
  require caller == stor0
  require amount < eth.balance(this.address)
  call stor0 with:
     value amount wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def bet(uint256 _diceOne, uint256 _diceTwo) payable: 
  require caller == tx.origin
  require _diceOne > 0
  require _diceOne <= 6
  require _diceTwo > 0
  require _diceTwo <= 6
  require call.value >= stor2
  require ext_code.size(stor1)
  call stor1.ra() with:
       gas gas_remaining wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_code.size(stor1)
  call stor1.rx() with:
       gas gas_remaining wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if _diceOne + _diceTwo != (2 * ext_call.return_data[0] % 6) + 2:
      log Roll(
            bool _won=0,
            uint256 _dice1=_diceOne,
            uint256 _dice2=_diceTwo,
            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
            uint256 _amount=0)
  else:
      if _diceTwo == _diceOne:
          if (ext_call.return_data[0] % 6) + 1 != (ext_call.return_data[0] % 6) + 1:
              log Roll(
                    bool _won=0,
                    uint256 _dice1=_diceOne,
                    uint256 _dice2=_diceTwo,
                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                    uint256 _amount=0)
              call caller with:
                 value call.value wei
                   gas 2300 * is_zero(value) wei
          else:
              if (ext_call.return_data[0] % 6) + 1 == 1:
                  log Roll(
                        bool _won=1,
                        uint256 _dice1=_diceOne,
                        uint256 _dice2=_diceTwo,
                        uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                        uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                        uint256 _amount=33 * call.value)
                  call caller with:
                     value 33 * call.value wei
                       gas 2300 * is_zero(value) wei
              else:
                  if (ext_call.return_data[0] % 6) + 1 != 6:
                      log Roll(
                            bool _won=1,
                            uint256 _dice1=_diceOne,
                            uint256 _dice2=_diceTwo,
                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                            uint256 _amount=30 * call.value)
                      call caller with:
                         value 30 * call.value wei
                           gas 2300 * is_zero(value) wei
                  else:
                      log Roll(
                            bool _won=1,
                            uint256 _dice1=_diceOne,
                            uint256 _dice2=_diceTwo,
                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                            uint256 _amount=33 * call.value)
                      call caller with:
                         value 33 * call.value wei
                           gas 2300 * is_zero(value) wei
      else:
          if (2 * ext_call.return_data[0] % 6) + 2 != 7:
              if 6 == (2 * ext_call.return_data[0] % 6) + 2:
                  if 5 == (2 * ext_call.return_data[0] % 6) + 2:
                      if 4 == (2 * ext_call.return_data[0] % 6) + 2:
                          if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                              log Roll(
                                    bool _won=1,
                                    uint256 _dice1=_diceOne,
                                    uint256 _dice2=_diceTwo,
                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                    uint256 _amount=16 * call.value)
                              call caller with:
                                 value 16 * call.value wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                  log Roll(
                                        bool _won=1,
                                        uint256 _dice1=_diceOne,
                                        uint256 _dice2=_diceTwo,
                                        uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _amount=10 * call.value)
                                  call caller with:
                                     value 10 * call.value wei
                                       gas 2300 * is_zero(value) wei
                              else:
                                  log Roll(
                                        bool _won=1,
                                        uint256 _dice1=_diceOne,
                                        uint256 _dice2=_diceTwo,
                                        uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _amount=16 * call.value)
                                  call caller with:
                                     value 16 * call.value wei
                                       gas 2300 * is_zero(value) wei
                      else:
                          if (2 * ext_call.return_data[0] % 6) + 2 != 10:
                              if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                  log Roll(
                                        bool _won=1,
                                        uint256 _dice1=_diceOne,
                                        uint256 _dice2=_diceTwo,
                                        uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _amount=16 * call.value)
                                  call caller with:
                                     value 16 * call.value wei
                                       gas 2300 * is_zero(value) wei
                              else:
                                  if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=8 * call.value)
                                      call caller with:
                                         value 8 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                          else:
                              if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                  log Roll(
                                        bool _won=1,
                                        uint256 _dice1=_diceOne,
                                        uint256 _dice2=_diceTwo,
                                        uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _amount=16 * call.value)
                                  call caller with:
                                     value 16 * call.value wei
                                       gas 2300 * is_zero(value) wei
                              else:
                                  if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=10 * call.value)
                                      call caller with:
                                         value 10 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                  else:
                      if (2 * ext_call.return_data[0] % 6) + 2 != 9:
                          if 4 == (2 * ext_call.return_data[0] % 6) + 2:
                              if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                  log Roll(
                                        bool _won=1,
                                        uint256 _dice1=_diceOne,
                                        uint256 _dice2=_diceTwo,
                                        uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _amount=16 * call.value)
                                  call caller with:
                                     value 16 * call.value wei
                                       gas 2300 * is_zero(value) wei
                              else:
                                  if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=10 * call.value)
                                      call caller with:
                                         value 10 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                          else:
                              if (2 * ext_call.return_data[0] % 6) + 2 != 10:
                                  if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=6 * call.value)
                                          call caller with:
                                             value 6 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                              else:
                                  if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=10 * call.value)
                                          call caller with:
                                             value 10 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                      else:
                          if 4 == (2 * ext_call.return_data[0] % 6) + 2:
                              if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                  log Roll(
                                        bool _won=1,
                                        uint256 _dice1=_diceOne,
                                        uint256 _dice2=_diceTwo,
                                        uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _amount=16 * call.value)
                                  call caller with:
                                     value 16 * call.value wei
                                       gas 2300 * is_zero(value) wei
                              else:
                                  if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=10 * call.value)
                                      call caller with:
                                         value 10 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                          else:
                              if (2 * ext_call.return_data[0] % 6) + 2 != 10:
                                  if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=8 * call.value)
                                          call caller with:
                                             value 8 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                              else:
                                  if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=10 * call.value)
                                          call caller with:
                                             value 10 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
              else:
                  if (2 * ext_call.return_data[0] % 6) + 2 != 8:
                      if 5 == (2 * ext_call.return_data[0] % 6) + 2:
                          if 4 == (2 * ext_call.return_data[0] % 6) + 2:
                              if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                  log Roll(
                                        bool _won=1,
                                        uint256 _dice1=_diceOne,
                                        uint256 _dice2=_diceTwo,
                                        uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _amount=16 * call.value)
                                  call caller with:
                                     value 16 * call.value wei
                                       gas 2300 * is_zero(value) wei
                              else:
                                  if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=10 * call.value)
                                      call caller with:
                                         value 10 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                          else:
                              if (2 * ext_call.return_data[0] % 6) + 2 != 10:
                                  if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=8 * call.value)
                                          call caller with:
                                             value 8 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                              else:
                                  if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=10 * call.value)
                                          call caller with:
                                             value 10 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                      else:
                          if (2 * ext_call.return_data[0] % 6) + 2 != 9:
                              if 4 == (2 * ext_call.return_data[0] % 6) + 2:
                                  if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=10 * call.value)
                                          call caller with:
                                             value 10 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                              else:
                                  if (2 * ext_call.return_data[0] % 6) + 2 != 10:
                                      if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=call.value)
                                              call caller with:
                                                 value call.value wei
                                                   gas 2300 * is_zero(value) wei
                                          else:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=16 * call.value)
                                              call caller with:
                                                 value 16 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                                  else:
                                      if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=10 * call.value)
                                              call caller with:
                                                 value 10 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                                          else:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=16 * call.value)
                                              call caller with:
                                                 value 16 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                          else:
                              if 4 == (2 * ext_call.return_data[0] % 6) + 2:
                                  if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=10 * call.value)
                                          call caller with:
                                             value 10 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                              else:
                                  if (2 * ext_call.return_data[0] % 6) + 2 != 10:
                                      if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=8 * call.value)
                                              call caller with:
                                                 value 8 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                                          else:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=16 * call.value)
                                              call caller with:
                                                 value 16 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                                  else:
                                      if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=10 * call.value)
                                              call caller with:
                                                 value 10 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                                          else:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=16 * call.value)
                                              call caller with:
                                                 value 16 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                  else:
                      if 5 == (2 * ext_call.return_data[0] % 6) + 2:
                          if 4 == (2 * ext_call.return_data[0] % 6) + 2:
                              if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                  log Roll(
                                        bool _won=1,
                                        uint256 _dice1=_diceOne,
                                        uint256 _dice2=_diceTwo,
                                        uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _amount=16 * call.value)
                                  call caller with:
                                     value 16 * call.value wei
                                       gas 2300 * is_zero(value) wei
                              else:
                                  if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=10 * call.value)
                                      call caller with:
                                         value 10 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                          else:
                              if (2 * ext_call.return_data[0] % 6) + 2 != 10:
                                  if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=8 * call.value)
                                          call caller with:
                                             value 8 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                              else:
                                  if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=10 * call.value)
                                          call caller with:
                                             value 10 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                      else:
                          if (2 * ext_call.return_data[0] % 6) + 2 != 9:
                              if 4 == (2 * ext_call.return_data[0] % 6) + 2:
                                  if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=10 * call.value)
                                          call caller with:
                                             value 10 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                              else:
                                  if (2 * ext_call.return_data[0] % 6) + 2 != 10:
                                      if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=6 * call.value)
                                              call caller with:
                                                 value 6 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                                          else:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=16 * call.value)
                                              call caller with:
                                                 value 16 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                                  else:
                                      if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=10 * call.value)
                                              call caller with:
                                                 value 10 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                                          else:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=16 * call.value)
                                              call caller with:
                                                 value 16 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                          else:
                              if 4 == (2 * ext_call.return_data[0] % 6) + 2:
                                  if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=10 * call.value)
                                          call caller with:
                                             value 10 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                              else:
                                  if (2 * ext_call.return_data[0] % 6) + 2 != 10:
                                      if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=8 * call.value)
                                              call caller with:
                                                 value 8 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                                          else:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=16 * call.value)
                                              call caller with:
                                                 value 16 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                                  else:
                                      if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=10 * call.value)
                                              call caller with:
                                                 value 10 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                                          else:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=16 * call.value)
                                              call caller with:
                                                 value 16 * call.value wei
                                                   gas 2300 * is_zero(value) wei
          else:
              if 6 == (2 * ext_call.return_data[0] % 6) + 2:
                  if 5 == (2 * ext_call.return_data[0] % 6) + 2:
                      if 4 == (2 * ext_call.return_data[0] % 6) + 2:
                          if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                              log Roll(
                                    bool _won=1,
                                    uint256 _dice1=_diceOne,
                                    uint256 _dice2=_diceTwo,
                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                    uint256 _amount=16 * call.value)
                              call caller with:
                                 value 16 * call.value wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                  log Roll(
                                        bool _won=1,
                                        uint256 _dice1=_diceOne,
                                        uint256 _dice2=_diceTwo,
                                        uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _amount=10 * call.value)
                                  call caller with:
                                     value 10 * call.value wei
                                       gas 2300 * is_zero(value) wei
                              else:
                                  log Roll(
                                        bool _won=1,
                                        uint256 _dice1=_diceOne,
                                        uint256 _dice2=_diceTwo,
                                        uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _amount=16 * call.value)
                                  call caller with:
                                     value 16 * call.value wei
                                       gas 2300 * is_zero(value) wei
                      else:
                          if (2 * ext_call.return_data[0] % 6) + 2 != 10:
                              if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                  log Roll(
                                        bool _won=1,
                                        uint256 _dice1=_diceOne,
                                        uint256 _dice2=_diceTwo,
                                        uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _amount=16 * call.value)
                                  call caller with:
                                     value 16 * call.value wei
                                       gas 2300 * is_zero(value) wei
                              else:
                                  if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=8 * call.value)
                                      call caller with:
                                         value 8 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                          else:
                              if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                  log Roll(
                                        bool _won=1,
                                        uint256 _dice1=_diceOne,
                                        uint256 _dice2=_diceTwo,
                                        uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _amount=16 * call.value)
                                  call caller with:
                                     value 16 * call.value wei
                                       gas 2300 * is_zero(value) wei
                              else:
                                  if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=10 * call.value)
                                      call caller with:
                                         value 10 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                  else:
                      if (2 * ext_call.return_data[0] % 6) + 2 != 9:
                          if 4 == (2 * ext_call.return_data[0] % 6) + 2:
                              if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                  log Roll(
                                        bool _won=1,
                                        uint256 _dice1=_diceOne,
                                        uint256 _dice2=_diceTwo,
                                        uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _amount=16 * call.value)
                                  call caller with:
                                     value 16 * call.value wei
                                       gas 2300 * is_zero(value) wei
                              else:
                                  if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=10 * call.value)
                                      call caller with:
                                         value 10 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                          else:
                              if (2 * ext_call.return_data[0] % 6) + 2 != 10:
                                  if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=6 * call.value)
                                          call caller with:
                                             value 6 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                              else:
                                  if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=10 * call.value)
                                          call caller with:
                                             value 10 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                      else:
                          if 4 == (2 * ext_call.return_data[0] % 6) + 2:
                              if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                  log Roll(
                                        bool _won=1,
                                        uint256 _dice1=_diceOne,
                                        uint256 _dice2=_diceTwo,
                                        uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _amount=16 * call.value)
                                  call caller with:
                                     value 16 * call.value wei
                                       gas 2300 * is_zero(value) wei
                              else:
                                  if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=10 * call.value)
                                      call caller with:
                                         value 10 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                          else:
                              if (2 * ext_call.return_data[0] % 6) + 2 != 10:
                                  if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=8 * call.value)
                                          call caller with:
                                             value 8 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                              else:
                                  if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=10 * call.value)
                                          call caller with:
                                             value 10 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
              else:
                  if (2 * ext_call.return_data[0] % 6) + 2 != 8:
                      if 5 == (2 * ext_call.return_data[0] % 6) + 2:
                          if 4 == (2 * ext_call.return_data[0] % 6) + 2:
                              if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                  log Roll(
                                        bool _won=1,
                                        uint256 _dice1=_diceOne,
                                        uint256 _dice2=_diceTwo,
                                        uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _amount=16 * call.value)
                                  call caller with:
                                     value 16 * call.value wei
                                       gas 2300 * is_zero(value) wei
                              else:
                                  if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=10 * call.value)
                                      call caller with:
                                         value 10 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                          else:
                              if (2 * ext_call.return_data[0] % 6) + 2 != 10:
                                  if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=8 * call.value)
                                          call caller with:
                                             value 8 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                              else:
                                  if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=10 * call.value)
                                          call caller with:
                                             value 10 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                      else:
                          if (2 * ext_call.return_data[0] % 6) + 2 != 9:
                              if 4 == (2 * ext_call.return_data[0] % 6) + 2:
                                  if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=10 * call.value)
                                          call caller with:
                                             value 10 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                              else:
                                  if (2 * ext_call.return_data[0] % 6) + 2 != 10:
                                      if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=5 * call.value)
                                              call caller with:
                                                 value 5 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                                          else:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=16 * call.value)
                                              call caller with:
                                                 value 16 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                                  else:
                                      if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=10 * call.value)
                                              call caller with:
                                                 value 10 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                                          else:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=16 * call.value)
                                              call caller with:
                                                 value 16 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                          else:
                              if 4 == (2 * ext_call.return_data[0] % 6) + 2:
                                  if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=10 * call.value)
                                          call caller with:
                                             value 10 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                              else:
                                  if (2 * ext_call.return_data[0] % 6) + 2 != 10:
                                      if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=8 * call.value)
                                              call caller with:
                                                 value 8 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                                          else:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=16 * call.value)
                                              call caller with:
                                                 value 16 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                                  else:
                                      if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=10 * call.value)
                                              call caller with:
                                                 value 10 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                                          else:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=16 * call.value)
                                              call caller with:
                                                 value 16 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                  else:
                      if 5 == (2 * ext_call.return_data[0] % 6) + 2:
                          if 4 == (2 * ext_call.return_data[0] % 6) + 2:
                              if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                  log Roll(
                                        bool _won=1,
                                        uint256 _dice1=_diceOne,
                                        uint256 _dice2=_diceTwo,
                                        uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                        uint256 _amount=16 * call.value)
                                  call caller with:
                                     value 16 * call.value wei
                                       gas 2300 * is_zero(value) wei
                              else:
                                  if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=10 * call.value)
                                      call caller with:
                                         value 10 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                          else:
                              if (2 * ext_call.return_data[0] % 6) + 2 != 10:
                                  if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=8 * call.value)
                                          call caller with:
                                             value 8 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                              else:
                                  if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=10 * call.value)
                                          call caller with:
                                             value 10 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                      else:
                          if (2 * ext_call.return_data[0] % 6) + 2 != 9:
                              if 4 == (2 * ext_call.return_data[0] % 6) + 2:
                                  if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=10 * call.value)
                                          call caller with:
                                             value 10 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                              else:
                                  if (2 * ext_call.return_data[0] % 6) + 2 != 10:
                                      if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=6 * call.value)
                                              call caller with:
                                                 value 6 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                                          else:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=16 * call.value)
                                              call caller with:
                                                 value 16 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                                  else:
                                      if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=10 * call.value)
                                              call caller with:
                                                 value 10 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                                          else:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=16 * call.value)
                                              call caller with:
                                                 value 16 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                          else:
                              if 4 == (2 * ext_call.return_data[0] % 6) + 2:
                                  if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                      log Roll(
                                            bool _won=1,
                                            uint256 _dice1=_diceOne,
                                            uint256 _dice2=_diceTwo,
                                            uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                            uint256 _amount=16 * call.value)
                                      call caller with:
                                         value 16 * call.value wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=10 * call.value)
                                          call caller with:
                                             value 10 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                              else:
                                  if (2 * ext_call.return_data[0] % 6) + 2 != 10:
                                      if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=8 * call.value)
                                              call caller with:
                                                 value 8 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                                          else:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=16 * call.value)
                                              call caller with:
                                                 value 16 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                                  else:
                                      if 3 == (2 * ext_call.return_data[0] % 6) + 2:
                                          log Roll(
                                                bool _won=1,
                                                uint256 _dice1=_diceOne,
                                                uint256 _dice2=_diceTwo,
                                                uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                uint256 _amount=16 * call.value)
                                          call caller with:
                                             value 16 * call.value wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          if (2 * ext_call.return_data[0] % 6) + 2 != 11:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=10 * call.value)
                                              call caller with:
                                                 value 10 * call.value wei
                                                   gas 2300 * is_zero(value) wei
                                          else:
                                              log Roll(
                                                    bool _won=1,
                                                    uint256 _dice1=_diceOne,
                                                    uint256 _dice2=_diceTwo,
                                                    uint256 _roll1=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _roll2=(ext_call.return_data[0] % 6) + 1,
                                                    uint256 _amount=16 * call.value)
                                              call caller with:
                                                 value 16 * call.value wei
                                                   gas 2300 * is_zero(value) wei
      require ext_call.success


