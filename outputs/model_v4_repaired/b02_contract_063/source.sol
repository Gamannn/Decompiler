pragma solidity ^0.4.24;

contract Vault {
    function balanceOf(address who) public view returns (uint);
    function withdraw(uint amount) public;
}

contract SacFarmer {
    function harvest() external returns(uint);
}

contract SacContract {
    address public owner;
    address public newOwner;
    uint public toSlaughter;
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function fetchvault() external {
        uint balance = Vault(0xB172BB8BaAE74F27Ade3211E0C145388dB4F8D8).balanceOf(this);
        assert(balance >= 0);
        Vault(0xB172BB8BaAE74F27Ade3211E0C145388dB4F8D8).withdraw(balance);
    }
    function sacUpto(address _sac) public payable {
        require(toSlaughter >= 1 ether);
        toSlaughter = sub(toSlaughter, msg.value);
        SacContract(_sac).validate.value(msg.value)();
    }
    function sub(uint a, uint b) internal pure returns (uint) {
        require(b <= a);
        return a - b;
    }
    function unfetchedVault() public view returns (uint) {
        return Vault(0xB172BB8BaAE74F27Ade3211E0C145388dB4F8D8).balanceOf(this);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        owner = _newOwner;
    }
    function fetchBalance() public onlyOwner {
        uint balance = sub(address(this).balance, toSlaughter);
        msg.sender.transfer(balance);
    }
    function () payable {}
    function harvestableBalance() view public returns(uint) {
        return sub(address(this).balance, toSlaughter);
    }
    function sacUp() public payable {
        toSlaughter = add(toSlaughter, msg.value);
    }
    function add(uint a, uint b) internal pure returns (uint) {
        uint c = a + b;
        assert(c >= a);
        return c;
    }
    function validate() external {
        SacFarmer(0xB172BB8BaAE74F27Ade3211E0C145388D3B4F8D8).harvest();
    }
}
