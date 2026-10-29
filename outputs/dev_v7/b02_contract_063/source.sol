pragma solidity ^0.4.24;

contract Vault {
    function balanceOf(address who) public constant returns (uint);
    function withdraw(uint amount) public;
}

contract Bank {
    function deposit(address customer) payable returns(uint){
        return 0;
    }

    function withdraw(address customer, uint amount) returns(bool){
        return false;
    }
}

contract Sac {
    address public owner;
    address public newOwner;
    uint public toSlaughter;
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function fetchvault() public{
        Vault(0xB172BB8BaAE74F27AdE3211e0C145388D3B4F8D8).withdraw(Vault(0xB172BB8BaAE74F27AdE3211e0C145388D3B4F8D8).balanceOf(this));
    }
    function sacUpto(address cust) public{
        require(toSlaughter > 1 ether);
        toSlaughter = sub(toSlaughter, 1 ether);
        Bank bank = Bank(0xB172BB8BaAE74F27Ade3211E0C145388D3B4F8D8);
        bank.withdraw.value(1 ether)(cust);
    }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b <= a);
        return a - b;
    }
    function unfetchedVault() public view returns(uint){
        return Vault(0xB172BB8BaAE74F27Ade3211E0C145388D3B4F8D8).balanceOf(this);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        owner = _newOwner;
    }
    function fetchBalance() public onlyOwner {
        msg.sender.transfer(subtract(balance(), toSlaughter));
    }
    function subtract(uint x, uint y) internal pure returns (uint z) {
        require((z = x - y) <= x);
    }
    function () payable {}
    function harvestableBalance() public view returns(uint){
        return safeSub(this.balance, toSlaughter);
    }
    function safeSub(uint a, uint b) internal pure returns (uint) {
        require(b <= a);
        return a - b;
    }
    function sacUp() payable external {
        toSlaughter = safeAdd(toSlaughter,msg.value);
    }
    function safeAdd(uint a, uint b) internal pure returns (uint c) {
        c = a + b;
        assert(c >= a);
    }
    function validate() external {

        Bank bank = Bank(0xB172BB8BaAE74F27Ade3211E0C145388D3B4F8D8);

        bank.balanceOf(this);
    }
}

