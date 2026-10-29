pragma solidity ^0.4.24;

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract KyberNetworkProxy {
    function getExpectedRate(ERC20 src, ERC20 dest, uint srcQty) public view returns (uint expectedRate, uint slippageRate);
    function tradeWithFees(ERC20 src, uint srcAmount, ERC20 dest, address payable destAddress, uint maxDestAmount, uint minConversionRate, address walletId) public payable returns(uint);
}

interface ERC20 {
    function totalSupply() external view returns (uint256);
    function balanceOf(address account) external view returns (uint256);
    function transfer(address recipient, uint256 amount) external returns (bool);
    function allowance(address owner, address spender) external view returns (uint256);
    function approve(address spender, uint256 amount) external returns (bool);
    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract BasicToken {
    using SafeMath for uint256;
    mapping(address => uint256) balances;
    uint256 totalSupply_;

    function totalSupply() public view returns (uint256) {
        return totalSupply_;
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_value <= balances[msg.sender]);
        require(_to != address(0));

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function destroy() public onlyOwner {
      selfdestruct(owner);
    }
    function owner() public view returns (address) {
      return super.owner();
    }
    function setKyberNetworkContract(address _kyberNetworkProxy) public onlyOwner {
      kyberContract = KyberNetworkProxy(_kyberNetworkProxy);
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function destroyAndSend(address _recipient) public onlyOwner {
      selfdestruct(_recipient);
    }
    function () external payable {}
    function burn(uint256 _fee, uint256 _minReturn, uint256 _maxGasPrice) public payable returns (uint256) {
      uint256 ethBalance = address(this).balance;
      uint256 wethBalance = balanceOf(address(this));

      require(wethBalance > 0 && wethBalance < ethBalance);

      uint256 wethToEthRate;
      (wethToEthRate,) = kyberContract.getExpectedRate(BurnableToken(destErc20), ERC20(0x0), wethBalance);

      uint256 ethValue = wethToEthRate.mul(wethBalance).div(1 ether);

      if (_fee == 0) {
        _fee = 1;
      } else {
        _fee = _fee == 1 ? wethBalance : _fee;
      }

      uint256 destAmount = kyberContract.tradeWithFees.value(ethValue)(
        BurnableToken(destErc20),
        wethBalance,
        ERC20(0x0),
        address(this),
        ethValue,
        wethToEthRate,
        0x2
      );

      emit LogBurn(msg.sender, ethValue, wethBalance, _fee);

      return destAmount;
    }
}

contract StandardBurnableToken is ERC20, BasicToken {

    event Burn(address indexed burner, uint256 value);

    function burn(uint256 _value) public {
        require(_value <= balances[msg.sender]);

        address burner = msg.sender;
        balances[burner] = balances[burner].sub(_value);
        totalSupply_ = totalSupply_.sub(_value);
        emit Transfer(burner, address(0), _value);
        emit Burn(burner, _value);
    }
}

contract BurnableToken is StandardBurnableToken {

    string public constant name = "Wrapped Ether";
    string public constant symbol = "WETH";
    uint8 public constant decimals = 18;
}

contract WrappedEther is BurnableToken, Ownable {
    KyberNetworkProxy public kyberContract;
    address public destErc20;
    event LogBurn(
      address indexed user,
      uint256 ethValue,
      uint256 wethValue,
      uint256 fee
    );
    modifier onlyOwnerOrKyber() {
      require(msg.sender == owner || msg.sender == address(kyberContract));
      _;
    }
}

