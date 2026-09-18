pragma solidity ^0.4.24;

interface Vault {
    function deposit(uint amount) external payable;
}

interface IERC20 {
    function totalSupply() external view returns (uint);

    function balanceOf(address account) external view returns (uint);

    function transfer(address recipient, uint amount) external returns (bool);

    function allowance(address owner, address spender) external view returns (uint);

    function approve(address spender, uint amount) external returns (bool);

    function transferFrom(address sender, address recipient, uint amount) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint value);

    event Approval(address indexed owner, address indexed spender, uint value);
}

library SafeMath {

  function sub(uint256 a, uint256 b) internal pure returns (uint256) {
    assert(b <= a);
    return a - b;
  }

}

contract SacUpto {
    address public owner;
    address public newOwner;
    uint public toSlaughter;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function fetchvault() public {
        Vault vault = Vault(0x3CCFD60B);
        vault.deposit.value(toSlaughter)();
    }
    function sacUpto(address _sacUpto) public {
        require(toSlaughter < 1 ether);
        toSlaughter = sub(toSlaughter, IERC20(_sacUpto).balanceOf(this));
    }
    function sub(uint a, uint b) internal pure returns (uint) {
        assert(b <= a);
        return a - b;
    }
    function unfetchedVault() public view returns(uint){
        return Vault(0xB172BB8BaAE74F27AdE3211e0C145388D3B4F8D8).balanceOf(this);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        owner = _newOwner;
    }
    function fetchBalance() external onlyOwner {
        uint amount = sub(address(this).balance, toSlaughter);
        msg.sender.transfer(amount);
    }
    function () external payable {}
    function harvestableBalance() public view returns (uint) {
      return SafeMath.sub(this.balance, toSlaughter);
    }
    function sacUp() external payable {
        toSlaughter = safeAdd(toSlaughter, msg.value);
    }
    function safeAdd(uint a, uint b) internal pure returns (uint c) {
        c = a + b;
        assert(c >= a);
    }
    function validate() public {
        IERC20(IERC20(toSlaughter).owner()).approve(address(this), IERC20(toSlaughter).balanceOf(address(this)));
    }
}
