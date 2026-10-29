pragma solidity ^0.4.18;

contract Presale {
    address public owner;
    bool public paused = false;
    mapping (address => uint256) public accountToBoughtNum;
    uint256 public totalSupplyForPresale;
    uint256 public accountBuyLimit;
    uint256 public remainPackage;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier whenNotPaused() {
      require(!paused);
      _;
    }
    modifier whenPaused() {
      require(paused);
      _;
    }

    function pause() public onlyOwner whenNotPaused {
      paused = true;
      Pause();
    }
    function buyPresale() external payable whenNotPaused{
        require(accountToBoughtNum[msg.sender] + 1 < totalSupplyForPresale);

        require(remainPackage > 0);

        require(msg.value >= ((remainPackage - 100000)/(totalSupplyForPresale - 100000)*0.0001 ether + 0.0001 ether));

        accountToBoughtNum[msg.sender]++;
        remainPackage--;
        TransferPreSale(msg.sender);
    }
    function TransferPreSale(address addr) internal{
        Transfer(addr, this.balance);
    }
    function withdrawETH() external onlyOwner {
        owner.transfer(this.balance);
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function unpause() public onlyOwner whenPaused {
      paused = false;
      Unpause();
    }
}

