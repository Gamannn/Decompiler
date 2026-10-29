pragma solidity ^0.4.18;

contract ERC20Basic {
  function totalSupply() public view returns (uint256);
  function balanceOf(address who) public view returns (uint256);
  function transfer(address to, uint256 value) public returns (bool);
  event Transfer(address indexed from, address indexed to, uint256 value);
}

contract ERC20 is ERC20Basic {
  function allowance(address owner, address spender) public view returns (uint256);
  function transferFrom(address from, address to, uint256 value) public returns (bool);
  function approve(address spender, uint256 value) public returns (bool);
  event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract Sale {
    address public developer;
    address public sale;
    ERC20 public token;
    bytes4 constant buySelector = bytes4(keccak256("buy()"));
    bytes4 constant buyWithFunctionSelector = bytes4(keccak256("buyWithFunction(bytes4)"));
    bytes4 constant buyWithAddressSelector = bytes4(keccak256("buyWithAddress(address)"));
    bytes4 constant buyWithAddressAndFunctionSelector = bytes4(keccak256("buyWithAddressAndFunction(address,bytes4)"));
    modifier onlySale { require(msg.sender == sale); _; }

    function buy() external payable {
        require(msg.value == 0);
        buyInternal();
    }
    function buyWithFunction(bytes4 func) external payable {
        require(msg.value == 0);
        buyWithFunctionInternal(func);
    }
    function buyWithAddress(address addr) external payable {
        require(msg.value == 0);
        require(developer == msg.sender);
        require(addr != address(0));
        buyWithAddressInternal(addr);
    }
    function buyInternal() internal onlySale {
        sale.transfer(this.balance);
    }
    function buyWithFunctionInternal(bytes4 func) internal onlySale {
        sale.call.value(this.balance)(func);
    }
    function buyWithAddressInternal(address addr) internal {
        require(developer == msg.sender);
        require(addr != address(0));
        addr.transfer(this.balance);
    }
    function withdrawETH() external {
      require(msg.sender == developer);
      developer.transfer(this.balance);
    }
    function withdrawToken(address _token) external {
      require(msg.sender == developer);

      if (!ERC20(_token).transfer(developer, ERC20(_token).balanceOf(this))) revert();
    }
}

