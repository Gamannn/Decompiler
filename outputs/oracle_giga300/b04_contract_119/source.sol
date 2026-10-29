pragma solidity ^0.4.18;

contract SkinPresale {
    address public owner;
    bool public paused = false;
    mapping (address => uint256) public accountToBoughtNum;
    uint256 public totalSupplyForPresale = 10000;
    uint256 public accountBuyLimit = 100;
    uint256 public remainPackage = 10000;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Pause();
    event Unpause();
    event BuyPresale(address account);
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

    function pause() onlyOwner whenNotPaused public {
      paused = true;
      Pause();
    }
    function buyPresale() payable external whenNotPaused {
        address account = msg.sender;

        require(accountToBoughtNum[account] + 1 < accountBuyLimit);

        require(remainPackage > 0);

        uint256 price = 20 finney + (10000 - remainPackage) / 500 * 10 finney;
        require(msg.value >= price);

        accountToBoughtNum[account] += 1;
        remainPackage -= 1;

        BuyPresale(account);
    }
    function withdrawETH() external onlyOwner {
        owner.transfer(this.balance);
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function unpause() onlyOwner whenPaused public {
      paused = false;
      Unpause();
    }
}

