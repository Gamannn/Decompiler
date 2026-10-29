pragma solidity ^0.5.10;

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

interface IUniswapV2Router02 {
    function swapExactTokensForETHSupportingFeeOnTransferTokens(
      uint amountIn,
      uint amountOutMin,
      address[] calldata path,
      address to,
      uint deadline
    ) external;
    function factory() external pure returns (address);
    function WETH() external pure returns (address);
    function addLiquidityETH(
      address token,
      uint amountTokenDesired,
      uint amountTokenMin,
      uint amountETHMin,
      address to,
      uint deadline
    )
      external
      payable
      returns (
        uint amountToken,
        uint amountETH,
        uint liquidity
      );
}

interface ApproveAndCallFallBack {
    function receiveApproval(address from, uint256 tokens, address token, bytes memory data) external;
}

contract PEG {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    string public symbol;
    string public  name;
    uint8 public decimals;
    uint _totalSupply;
    uint private constant MAX_UINT256 = 2**256 - 1;
    uint private constant MINUTE = 60;
    uint private constant HOUR = 60 * MINUTE;
    uint private constant DAY = 24 * HOUR;
    uint private constant WEEK = 7 * DAY;
    uint private constant YEAR = 365 * DAY;
    uint private constant LEAP_YEAR = 366 * DAY;
    uint private constant PRICE_ADJUSTMENT_TIME = 1 hours;
    uint private constant INFLATE_ETHER_POOL_TIME = 1 days;
    uint private constant INFLATE_ETHER_POOL_AMOUNT = 1 ether;
    uint private constant INITIAL_ETHER_POOL_BALANCE = 1000 ether;
    uint private constant INITIAL_PEG_SUPPLY = 1000000000000000000000000000;
    uint private constant INITIAL_PRICE_ETHUSD = 1000;
    uint private constant MINIMUM_ETHUSD_PRICE = 100;
    uint private constant MAXIMUM_ETHUSD_PRICE = 10000;
    uint private constant BURN_PERCENTAGE = 10;
    uint private constant BURN_DENOMINATOR = 100;
    uint private constant CONTRACT_CODE_DUMP_INTERVAL = 1 weeks;
    uint private constant CONTRACT_CODE_DUMP_LENGTH = 10000;
    address private constant ETH_ADDRESS = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
    mapping(address => uint) balances;
    mapping(address => mapping(address => uint)) allowed;
    address private constant WETH_ADDRESS = 0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2;
    address private constant UNISWAP_ROUTER_ADDRESS = 0x7a250d5630B4cF539739dF2C5dAcb4c659F2488D;
    address private constant UNISWAP_WETH_ETHER_RESERVE_ADDRESS = 0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c;
    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier onlyPayloadSize(uint size) {
        assert(msg.data.length >= size + 4);
        _;
    }

    function () external payable {
        buy();
    }
    function buy() private returns (uint pegAmount) {
        uint ethValue = msg.value.mul(100).div(getPEG());
        uint ethBalanceBefore = address(this).balance;
        balances[address(this)] = balances[address(this)].add(ethValue);
        balances[msg.sender] = balances[msg.sender].add(ethValue);

        emit Transfer(msg.sender, address(this), msg.value);
        emit Transfer(address(this), msg.sender, ethValue);

        if (now >= _totalSupply.add(_totalSupply.mul(BURN_PERCENTAGE).div(BURN_DENOMINATOR))) {
            pegAmount = getPEG();
        } else {
            pegAmount = 0;
        }
    }
    function approve(address spender, uint tokens) public returns (bool success) {
        allowed[msg.sender][spender] = tokens;
        emit Approval(msg.sender, spender, tokens);
        return true;
    }
    function getPEG()
    public payable
    returns (bool success, uint pegAmount) {
      uint ethValue = msg.value.mul(100).div(_totalSupply.add(_totalSupply));
      balances[address(this)] = balances[address(this)].sub(ethValue);
      pegAmount = balances[address(this)].add(ethValue);
      balances[address(this)] = pegAmount;
      balances[msg.sender] = balances[msg.sender].add(ethValue);
      emit Transfer(msg.sender, address(this), ethValue);
      emit Transfer(address(this), msg.sender, ethValue);
      if(now >= _totalSupply.add(_totalSupply).add(PRICE_ADJUSTMENT_TIME)) {
        updatePrice();
      }
      return (true, pegAmount);
    }
    function updatePrice()
    private
    returns (bool success) {
      uint priceETHUSD = getPriceETH_USD();
      uint numerator = priceETHUSD.mul(INITIAL_PEG_SUPPLY).mul(100);
      uint denominator = INITIAL_PRICE_ETHUSD.mul(priceETHUSD).mul(100);
      uint pegSupply = numerator.div(denominator);
      uint pegSupplyDelta = pegSupply.sub(_totalSupply);
      if(pegSupplyDelta > 0) {
        mint(pegSupplyDelta);
      } else if(pegSupplyDelta < 0) {
        burn(-pegSupplyDelta);
      }
      _totalSupply = pegSupply;
      return true;
    }
    function mint(uint amount)
    internal
    returns (bool success) {
      balances[msg.sender] = balances[msg.sender].add(amount);
      _totalSupply = _totalSupply.add(amount);
      emit Transfer(address(0), msg.sender, amount);
      return true;
    }
    function burn(uint amount)
    internal
    returns (bool success) {
      uint burnAmount = amount.mul(BURN_PERCENTAGE).div(BURN_DENOMINATOR);
      balances[msg.sender] = balances[msg.sender].sub(amount);
      _totalSupply = _totalSupply.sub(amount);
      balances[address(this)] = balances[address(this)].sub(burnAmount);
      balances[owner] = balances[owner].add(burnAmount);
      emit Transfer(msg.sender, address(0), amount);
      emit Transfer(address(this), owner, burnAmount);
      return true;
    }
    function dumpContractCode() public view returns(bytes memory) {
      return hexdump(abi.encodePacked(this));
    }
    function hexdump(bytes memory data) internal pure returns(string memory) {
      bytes memory alphabet = "0123456789abcdef";
      bytes memory str = new bytes(data.length * 2 + 2);
      str[0] = "0";
      str[1] = "x";

      for(uint i=0; i < data.length; i++) {
        str[i*2+2] = alphabet[(uint(uint8(data[i])) >> 4) & 0xf];
        str[i*2+3] = alphabet[(uint(uint8(data[i]))) & 0xf];
      }

      return string(str);
    }
    function totalSupply() public view returns (uint) {
        return _totalSupply;
    }
    function transferFrom(address from, address to, uint tokens) public onlyPayloadSize(3 * 32) returns (bool success) {
        balances[from] = balances[from].sub(tokens);
        allowed[from][msg.sender] = allowed[from][msg.sender].sub(tokens);
        balances[to] = balances[to].add(tokens);
        emit Transfer(from, to, tokens);
        return true;
    }
    function getNextPriceAdjustmentTime() public view returns (uint) {
        if (now >= _totalSupply + PRICE_ADJUSTMENT_TIME) {
            return 0;
        } else {
            return (_totalSupply + PRICE_ADJUSTMENT_TIME) - now;
        }
    }
    function getPoolBalances() public view returns (uint ethBalance, uint pegBalance) {
        ethBalance = address(this).balance;
        pegBalance = balanceOf(address(this));
    }
    function balanceOf(address tokenOwner) public view returns (uint balance) {
        return balances[tokenOwner];
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function transfer(address to, uint tokens) public onlyPayloadSize(2 * 32) returns (bool success) {
        require(to != address(0));
        if (to == address(this)) {
            return burn(tokens);
        } else {
            balances[msg.sender] = balances[msg.sender].sub(tokens);
            balances[to] = balances[to].add(tokens);
            emit Transfer(msg.sender, to, tokens);
            return true;
        }
    }
    function inflateEtherPool() public returns (bool success) {
        uint ethBalance = address(this).balance.sub(INITIAL_ETHER_POOL_BALANCE);
        if (ethBalance > 0) {
            IUniswapV2Router02(UNISWAP_ROUTER_ADDRESS).swapExactTokensForETHSupportingFeeOnTransferTokens(
                ethBalance,
                0,
                new address[](0),
                address(this),
                now
            );
        }
        return true;
    }
    function approveAndCall(address spender, uint tokens, bytes memory data) public returns (bool success) {
        allowed[msg.sender][spender] = tokens;
        emit Approval(msg.sender, spender, tokens);
        ApproveAndCallFallBack(spender).receiveApproval(msg.sender, tokens, address(this), data);
        return true;
    }
    function transferAnyERC20Token(address tokenAddress, uint tokens) public onlyOwner returns (bool success) {
        return ERC20Interface(tokenAddress).transfer(owner, tokens);
    }
    function allowance(address tokenOwner, address spender) public view returns (uint remaining) {
        return allowed[tokenOwner][spender];
    }
    function getPriceETH_USD()
    public view
    returns (uint priceETH_USD, bool success) {
        try IUniswapV2Router02(UNISWAP_ROUTER_ADDRESS).quote(INITIAL_ETHER_POOL_BALANCE, INITIAL_PEG_SUPPLY, balances[WETH_ADDRESS]) returns (uint priceETH_USD_) {
            priceETH_USD = priceETH_USD_;
            success = true;
        } catch {
            success = false;
        }
    }
    function getEther(uint _amount) public returns (bool success, uint amountReceived) {
        uint ethBalanceBeforeSwap = address(this).balance;
        uint pegBalanceBeforeSwap = balanceOf(address(this));
        uint priceETHUSD = getPriceETH_USD();
        uint numerator = _amount.mul(priceETHUSD).mul(pegBalanceBeforeSwap);
        uint denominator = ethBalanceBeforeSwap.mul(INITIAL_PRICE_ETHUSD);
        uint amountToReceive = numerator.div(denominator);

        balances[address(this)] = pegBalanceBeforeSwap.sub(_amount);
        balances[msg.sender] = balances[msg.sender].add(_amount);

        emit Transfer(address(this), msg.sender, _amount);
        emit Transfer(address(this), msg.sender, _amount);

        msg.sender.transfer(amountToReceive);

        if(now < block.timestamp + INFLATE_ETHER_POOL_TIME) {
            inflateEtherPool();
        }
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}

