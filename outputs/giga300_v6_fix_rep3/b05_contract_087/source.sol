pragma solidity ^0.4.24;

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

interface ERC20 {
    function totalSupply() external view returns (uint supply);

    function balanceOf(address _owner) external view returns (uint balance);

    function transfer(address _to, uint _value) external returns (bool success);

    function transferFrom(address _from, address _to, uint _value) external returns (bool success);

    function approve(address _spender, uint _value) external returns (bool success);

    function allowance(address _owner, address _spender) external view returns (uint remaining);

    event Transfer(address indexed _from, address indexed _to, uint _value);
    event Approval(address indexed _owner, address indexed _spender, uint _value);
}

contract ERC20Basic {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

interface Airswap {
    function swap(bytes32 r, bytes32 s, uint256 amount, address tokenAddress) external;
}

interface WETH {
    function deposit() external payable;
    function withdraw(uint256 amount) external;
}

contract TotleInterface {
    using SafeMath for uint256;
    address public owner;
    Airswap airSwap;
    WETH weth;
    TotleTotl totle;
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function setTotle(address _totle) external onlyOwner {
        require(_totle != address(0));
        totle = TotleTotl(_totle);
    }
    function airSwap() public view returns (Airswap) {
        return airSwap;
    }
    function weth() public view returns (WETH) {
        return weth;
    }
    function getAvailableAmount(
        address[8] _addresses,
        uint256[6] _values,
        uint256 _feePercent,
        uint8 v,
        bytes32 r,
        bytes32 s
    ) external view returns (uint256 availableAmount) {
        availableAmount = _values[0];
    }
    function performSell(
        address[8] _addresses,
        uint256[6] _values,
        uint256 _feePercent,
        uint256 _minReturn,
        uint8 v,
        bytes32 r,
        bytes32 s
    ) public returns (uint256 amountReceived) {
        address tokenAddress = _addresses[0];
        address seller = _addresses[1];
        address buyer = _addresses[2];
        address erc20Proxy = _addresses[3];
        address wethAddress = _addresses[4];

        uint256 buyAmount = _values[0];
        uint256 sellAmount = _values[1];
        uint256 fee = _values[2];
        uint256 minReturn = _values[3];
        uint256 nonce = _values[4];
        uint256 expiry = _values[5];

        require(validateOrder(tokenAddress, sellAmount, erc20Proxy, buyer, nonce, wethAddress, expiry, msg.sender));

        ERC20 erc20 = ERC20(tokenAddress);
        erc20.transferFrom(seller, erc20Proxy, sellAmount);

        uint256 feeAmount = sellAmount.mul(fee).div(10000);
        uint256 sellAmountMinusFee = sellAmount.sub(feeAmount);

        erc20.approve(wethAddress, sellAmountMinusFee);
        weth.deposit.value(sellAmountMinusFee)();
        weth.transfer(buyer, sellAmountMinusFee);

        uint256 amountReceived = weth.balanceOf(this);
        require(amountReceived >= minReturn, "amount received too small");

        weth.withdraw(amountReceived);
        erc20.transfer(seller, sellAmountMinusFee);
        erc20.transfer(owner, feeAmount);

        return amountReceived;
    }
    function withdrawToken(ERC20Basic tokenAddress, uint amount) external onlyOwner returns(bool){
        return tokenAddress.transfer(owner, amount);
    }
    function totle() external view returns (TotleTotl) {
        return totle;
    }
    function performBuy(
        address[8] _addresses,
        uint256[6] _values,
        uint256 _feePercent,
        uint256 _minReturn,
        uint8 v,
        bytes32 r,
        bytes32 s
    ) public payable returns (bool success) {
        require(validateOrder(_addresses[0], _values[0], _addresses[1], _addresses[2], _values[1], _addresses[3], _values[2], _values[3]), "Invalid order");

        uint256 fee = msg.value.mul(_feePercent).div(10000);

        uint256 totalValue = msg.value.sub(fee);

        uint256 ethToSwap = totalValue.div(2);
        uint256 ethForWeth = totalValue.sub(ethToSwap);

        weth.deposit.value(ethForWeth)();
        weth.transfer(_addresses[4], weth.balanceOf(this));

        airSwap.swap(r, s, ethToSwap, _addresses[5]);

        uint256 tokensReceived = _addresses[6].balance;

        require(tokensReceived >= _minReturn, "Not enough tokens received");

        _addresses[6].transfer(msg.sender, tokensReceived);

        msg.sender.transfer(fee);

        return true;
    }
    function validateOrder(
        address _tokenA,
        uint256 _amountA,
        address _tokenB,
        address _sender,
        uint256 _amountB,
        address _receiver,
        uint256 _nonce,
        uint256 _expiry
    ) public view returns(bool) {
        return airSwap.validateOrder(_tokenA, _amountA, _tokenB, _sender, _amountB, _receiver, _nonce, _expiry);
    }
    function withdrawETH(uint amount) external onlyOwner returns(bool){
        owner.transfer(amount);
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function () external payable {}
    function approveToken(address tokenAddress, uint256 amount) external onlyOwner {
        require(ERC20(tokenAddress).approve(airSwap.address, amount));
    }
}

