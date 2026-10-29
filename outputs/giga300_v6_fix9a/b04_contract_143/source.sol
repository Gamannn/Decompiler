pragma solidity ^0.4.11;

contract EtherBox {
    address owner;
    uint constant private boxSize = 0.001 ether;
    uint constant private maxBet = 0.01 ether;
    uint constant private minBet = 0.001 ether;
    uint constant private houseEdge = 10;
    uint constant private checkContractBalance_ = 0.001 ether;
    mapping(address => Bet[]) bets;
    struct Bet {
        uint amount;
        uint timestamp;
        bool collected;
    }
    event LogBet(address indexed sender, uint amount);
    event LogCollect(address indexed sender, uint amount);
    modifier onlyOwner { if (msg.sender != owner) throw; _; }

    function () {
        throw;
    }
    function kill() onlyOwner {
        suicide(owner);
    }
    function checkContractBalance() constant returns (uint balance) {
        return this.balance;
    }
    function bet(uint value1, uint value2) payable onlyOwner {

        require(value1 > 0 && value1 <= 6);
        require(value2 > 0 && value2 <= 6);

        require(msg.value >= boxSize);

        uint random = getRandom();
        uint sum = value1 + value2;
        uint total = value1 + value2 + random + (random+1)%6;

        uint payout = 0;

        if(sum == total) {
            if(value1 == random || value2 == random) {
                if(random == 1 || random == 6) {
                    payout = msg.value * 33;
                } else {
                    payout = msg.value * 36;
                }
            }

            LogBet(msg.sender, value1, value2, random, (random+1)%6, payout);
        } else {
            LogBet(msg.sender, value1, value2, random, (random+1)%6, 0);
        }

        if(!msg.sender.send(payout)) throw;
    }
    function getRandom() private returns (uint) {
        return uint(keccak256(block.blockhash(block.number - 1), block.timestamp, this));
    }
    function collect(uint amount) onlyOwner {
        if (amount >= this.balance) throw;
        if (!owner.send(amount)) throw;
    }
}

