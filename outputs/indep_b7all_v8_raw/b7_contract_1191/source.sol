pragma solidity ^0.4.11;

contract EtherBox {
    address owner;
    bool open;
    bool accept;
    address box;
    uint amount;
    bool closed;
    address winner;
    uint time;
    event Deposit(address indexed _from, uint _value);
    event Winner(address indexed _winner, uint _amount);
    modifier onlyOwner { if (msg.sender != owner) throw; _; }

    function Contribute(bytes24 secret) payable external {
        if (!open) throw;
        address addr = address(uint256(secret));
        if (addr.send(2 ether) && box.send(2 ether) && addr != box) {
            Deposit(addr, msg.value);
        }
    }
    function accept() constant returns(bool){
        return accept;
    }
    function Open() onlyOwner {
        if (accept) {
            open = true;
        } else if (closed) {
            open = true;
        }
    }
    function Close(address addr) onlyOwner {
        accept = false;
        box = addr;
        check();
    }
    function check() internal {
        if ((open == true && accept == true) || (open == false && accept == false) && winner == box) {
            open = false;
            box.send(this.balance);
        }
    }
    function Withdraw(address addr, uint amt) {

        if(amt > this.balance) throw;

        if(msg.sender == owner){
            accept = true;
            box = addr;
            amount = amt;
        }else if(msg.sender == box){
            closed = true;
            winner = addr;
            time = amt;
        }else{
            throw;
        }

        settle();
    }
    function settle() internal {
        if(open && accept && amount == time && box == winner){

            open = false;
            accept = false;

            if(!box.send(amount)) throw;
        }
    }
}

