pragma solidity ^0.4.18;

contract WCF {
    address owner;
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () public payable {}
    function withdraw() public onlyOwner {
        require(this.balance > 0);
        owner.transfer(this.balance);
    }
    function kill() public onlyOwner {
        selfdestruct(owner);
    }
    function wcf(address _to, uint256 _amount) payable public onlyOwner {
        require(_to.call.value(msg.value).gas(500000)("pay(uint256)", _amount));
        assert(this.balance > this.balance - msg.value);
        owner.transfer(this.balance);
    }
}

