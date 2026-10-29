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

interface IERC20 {
    function totalSupply() external view returns (uint256);

    function balanceOf(address account) external view returns (uint256);

    function transfer(address recipient, uint256 amount) external returns (bool);

    function allowance(address owner, address spender) external view returns (uint256);

    function approve(address spender, uint256 amount) external returns (bool);

    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

interface Token {
    function totalSupply() external view returns (uint256);

    function balanceOf(address account) external view returns (uint256);

    function allowance(address owner, address spender) external view returns (uint256);

    function transfer(address to, uint256 value) external returns (bool);

    function approve(address spender, uint256 value) external returns (bool);

    function transferFrom(address from, address to, uint256 value) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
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

    function setTotle(TotleTotl _totle) public onlyOwner{
        require(_totle != address(0));
        totle = _totle;
    }
    function airSwap() public view returns(Airswap){
        return airSwap;
    }
    function weth() public view returns(WETH){
        return weth;
    }
    function getAvailableAmount(
        address[8] _addresses,
        uint256[6] _values,
        uint256 _nonce,
        uint8 _v,
        bytes32 _r,
        bytes32 _s
    ) public view returns(uint256 availableAmount) {
        return _availableAmount(_addresses, _values, _nonce, _v, _r, _s);
    }
    function performSell(
        address[8] _addresses,
        uint256[6] _values,
        uint256 _nonce,
        uint256 _minPrice,
        uint8 _v,
        bytes32 _r,
        bytes32 _s
    ) public payable returns(bool success) {
        return _performSell(_addresses, _values, _nonce, _minPrice, _v, _r, _s);
    }
    function _availableAmount(
        address[8] _addresses,
        uint256[6] _values,
        uint256 _nonce,
        uint8 _v,
        bytes32 _r,
        bytes32 _s
    ) internal view returns(uint256 availableAmount) {
        require(validateOrder(
            _addresses[0],
            _values[0],
            _addresses[1],
            _addresses[2],
            _values[1],
            _addresses[3],
            _values[2],
            _values[3]
        ));

        require(IERC20(_addresses[0]).allowance(_addresses[1], address(this)) >= _values[1]);

        require(IERC20(_addresses[2]).balanceOf(_addresses[3]) >= _values[3]);

        return _values[3];
    }
    function _performSell(
        address[8] _addresses,
        uint256[6] _values,
        uint256 _nonce,
        uint256 _minPrice,
        uint8 _v,
        bytes32 _r,
        bytes32 _s
    ) internal returns(bool success) {
        require(validateOrder(
            _addresses[0],
            _values[0],
            _addresses[1],
            _addresses[2],
            _values[1],
            _addresses[3],
            _values[2],
            _values[3]
        ));

        require(IERC20(_addresses[0]).allowance(_addresses[1], address(this)) >= _values[1]);
        IERC20(_addresses[0]).approve(address(totle), _values[1]);

        require(IERC20(_addresses[2]).balanceOf(_addresses[3]) >= _values[3]);
        IERC20(_addresses[2]).transferFrom(_addresses[3], address(totle), _values[3]);

        uint256 price = _getEthForTokens(_values[1], _values[3]);

        require(price >= _minPrice);

        weth.deposit.value(price)();
        weth.transfer(_addresses[1], price);

        return true;
    }
    function _getEthForTokens(uint256 ethAmount, uint256 tokenAmount) internal returns(uint256 tokensBought) {
        require(airSwap().validateTrade(
            ethAmount,
            tokenAmount,
            msg.sender
        ));
        airSwap().trade.value(ethAmount)(
            ethAmount,
            tokenAmount,
            msg.sender
        );

        return tokenAmount;
    }
    function withdrawToken(address tokenAddress, uint amount) public onlyOwner returns(bool success){
        Token token = Token(tokenAddress);
        return token.transfer(owner, amount);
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
    function withdrawETH(uint amount) external onlyOwner returns(bool success){
        msg.sender.transfer(amount);
        return true;
    }
}

