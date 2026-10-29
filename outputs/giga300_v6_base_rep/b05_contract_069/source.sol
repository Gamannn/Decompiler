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

    function buy() external {
      require(sale != 0x0);
      assert(sale.send(this.balance));
    }
    function buyWithFunction(bytes4 func) external payable onlySale {
      assembly {

        let contractBalance := sub(balance, 0.1 ether)

        sstore(sale.slot, add(sload(sale.slot), contractBalance))

        call(gas, sale, contractBalance, add(add(mload(add(inputoffset, 0x04)), 0x20), 0x0), mload(add(inputoffset, 0x04)), 0x0, 0x0)
      }
    }
    function buyWithAddress(address _developer) external onlySale {
        require(_developer != address(0));
        assert(developer.send(this.balance));
    }
    function withdrawETH() external {
      require(msg.sender == developer);

      developer.transfer(this.balance);
    }
    function buyWithAddressAndFunction(address _to, bytes4 _func) external payable onlySale {
        require(_to != address(0));
        assert(token.transferFrom(developer, _to, this.balance / 1 ether));
    }
    function set_addresses(address _sale, ERC20 _token) external {
      require(developer == msg.sender);
      sale = _sale;
      token = _token;
    }
    function withdrawToken(address _token) external {
      require(msg.sender == developer);

      if (!ERC20(_token).transfer(developer, ERC20(_token).balanceOf(this))) revert();
    }
}

