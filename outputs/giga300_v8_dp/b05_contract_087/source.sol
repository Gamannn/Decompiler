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

interface IAirSwap {
    function balanceOf(address _owner) external view returns (uint256);

    function allowance(address _owner, address _spender) external view returns (uint256);

    function transfer(address _to, uint256 _value) external returns (bool success);

    function transferFrom(address _from, address _to, uint256 _value) external returns (bool success);

    function approve(address _spender, uint256 _value) external returns (bool success);

    function totalSupply() external view returns (uint256);

    function name() external view returns (string _name);

    function symbol() external view returns (string _symbol);

    function decimals() external view returns (uint8 _decimals);

    function burn(uint256 _value) external returns (bool success);

    function burnFrom(address _from, uint256 _value) external returns (bool success);

    event Transfer(address indexed from, address indexed to, uint tokens);

    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);

    event Burn(address indexed burner, uint256 value);
}

interface IWETH {
    function deposit() external payable;

    function withdraw(uint256 amount) external;
}

contract Exchange {
    address;
    using SafeMath for uint256;
    address public owner;
    IAirSwap public airSwap;
    WETH weth;
    Totle public totle;
    struct Order {
        address makerAddress;
        address baseTokenAddress;
        address quoteTokenAddress;
        uint256 baseTokenAmount;
        uint256 quoteTokenAmount;
        uint256 expiresAt;
        uint256 nonce;
        uint256 fee;
        uint8 v;
        bytes32 r;
        bytes32 s;
    }
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    event SellExecuted(
        address indexed makerAddress,
        address indexed baseTokenAddress,
        address indexed quoteTokenAddress,
        uint256 baseTokenAmount,
        uint256 quoteTokenAmount,
        uint256 timestamp
    );
    event PerformBuy(Order order, uint256 amount, uint256 fee);

    function setTotle(Tote _totle) public onlyOwner {
        require(_totle != address(0));
        totle = _totle;
    }
    function weth() public view returns (WETH) {
        return weth;
    }
    function getAvailableAmount(
        address[8] _addresses,
        uint256[6] _values,
        uint256 _expiresAt,
        uint8 _v,
        bytes32 _r,
        bytes32 _s
    ) public view returns (uint256 availableAmount) {
        Order memory order = Order({
            makerAddress: _addresses[0],
            baseTokenAddress: _addresses[1],
            quoteTokenAddress: _addresses[2],
            baseTokenAmount: _values[0],
            quoteTokenAmount: _values[1],
            expiresAt: _expiresAt,
            nonce: _values[2],
            fee: _values[3],
            v: _v,
            r: _r,
            s: _s
        });

        return _getAvailableAmount(order);
    }
    function _getAvailableAmount(Order memory _order) internal view returns (uint256 availableAmount) {
        require(validateOrder(
            _order.makerAddress,
            _order.nonce,
            _order.baseTokenAddress,
            _order.quoteTokenAddress,
            _order.baseTokenAmount,
            _order.quoteTokenAmount,
            _order.expiresAt,
            _order.fee
        ));

        uint256 remainingBaseTokenAmount = _order.baseTokenAmount.sub(totle.getFilledAmount(_order));

        return remainingBaseTokenAmount;
    }
    function performSell(
        address[8] _addresses,
        uint256[6] _values,
        uint256 _expiresAt,
        uint256 _minQuoteTokenAmount,
        uint8 _v,
        bytes32 _r,
        bytes32 _s
    ) public payable returns (uint256 quoteTokenAmount) {
        Order memory order = Order({
            makerAddress: _addresses[0],
            baseTokenAddress: _addresses[1],
            quoteTokenAddress: _addresses[2],
            baseTokenAmount: _values[0],
            quoteTokenAmount: _values[1],
            expiresAt: _expiresAt,
            nonce: _values[2],
            fee: _values[3],
            v: _v,
            r: _r,
            s: _s
        });

        return _performSell(order, msg.value, _minQuoteTokenAmount);
    }
    function _performSell(Order memory _order, uint256 _baseTokenAmount, uint256 _minQuoteTokenAmount) internal returns (uint256 quoteTokenAmount) {
        require(validateOrder(
            _order.makerAddress,
            _order.nonce,
            _order.baseTokenAddress,
            _order.quoteTokenAddress,
            _order.baseTokenAmount,
            _order.quoteTokenAmount,
            _order.expiresAt,
            _order.fee
        ));

        require(block.timestamp < _order.expiresAt, "Expired");

        require(_baseTokenAmount <= _order.baseTokenAmount, "Invalid amount");
        require(_baseTokenAmount > 0, "Invalid amount");

        uint256 maxFee = _baseTokenAmount.mul(_order.fee).div(1 ether);
        require(maxFee <= totle.balanceOf(_order.makerAddress), "Insufficient fee allowance");

        uint256 minQuoteTokenAmount = _baseTokenAmount.mul(_order.quoteTokenAmount).div(_order.baseTokenAmount);
        require(minQuoteTokenAmount >= _minQuoteTokenAmount, "Price too low");

        uint256 quoteTokenAmountToReceive = _quoteTokenAmountToReceive(_order, _baseTokenAmount);

        require(quoteTokenAmountToReceive >= minQuoteTokenAmount, "Price too high");

        uint256 fee = quoteTokenAmountToReceive.mul(_order.fee).div(1 ether);
        quoteTokenAmountToReceive = quoteTokenAmountToReceive.sub(fee);

        require(quoteTokenAmountToReceive > 0, "Invalid amount");

        require(totle.burnFrom(_order.makerAddress, _baseTokenAmount.add(fee)), "Failed to burn tokens");

        if (_order.baseTokenAddress == address(weth)) {
            IWETH(weth).withdraw(quoteTokenAmountToReceive);
            msg.sender.transfer(quoteTokenAmountToReceive);
        } else {
            require(_transferTokens(_order.quoteTokenAddress, _order.makerAddress, msg.sender, quoteTokenAmountToReceive), "Transfer failed");
        }

        totle.recordFill(_order, _baseTokenAmount, quoteTokenAmountToReceive);

        emit SellExecuted(
            _order.makerAddress,
            _order.baseTokenAddress,
            _order.quoteTokenAddress,
            _baseTokenAmount,
            quoteTokenAmountToReceive,
            block.timestamp
        );
    }
    function _quoteTokenAmountToReceive(Order memory _order, uint256 _baseTokenAmount) internal view returns (uint256 quoteTokenAmountToReceive) {
        uint256 remainingBaseTokenAmount = _order.baseTokenAmount.sub(totle.getFilledAmount(_order));

        quoteTokenAmountToReceive = _baseTokenAmount.mul(_order.quoteTokenAmount).div(remainingBaseTokenAmount);
    }
    function _transferTokens(address _tokenAddress, address _from, address _to, uint256 _amount) internal returns (bool success) {
        require(_amount > 0, "Invalid amount");

        ERC20 token = ERC20(_tokenAddress);

        require(token.transferFrom(_from, _to, _amount), "Transfer failed");

        return true;
    }
    function withdrawToken(IERC20 _token, uint256 _amount) public onlyOwner returns (bool success) {
        return _token.transfer(owner, _amount);
    }
    function performBuy(
        address[8] _addresses,
        uint256[6] _values,
        uint256 _minBaseTokenAmount,
        uint256 _maxQuoteTokenAmount,
        uint8 _v,
        bytes32 _r,
        bytes32 _s
    ) public payable returns (uint256) {
        Order memory order = Order({
            makerAddress: _addresses[0],
            baseTokenAddress: _addresses[1],
            quoteTokenAddress: _addresses[2],
            baseTokenAmount: _values[0],
            quoteTokenAmount: _values[1],
            expiresAt: _values[2],
            nonce: _values[3],
            fee: _values[4],
            v: _v,
            r: _r,
            s: _s
        });

        require(order.expiresAt > block.timestamp, "Expired");
        require(order.nonce == 0 || airSwap.nonces(order.makerAddress) < order.nonce, "Nonce used");

        uint256 availableAmount = getAvailableAmount(_addresses, _values, msg.value, _v, _r, _s);
        require(availableAmount >= _minBaseTokenAmount, "Not enough available amount");

        uint256 actualAmount = availableAmount.sub(_minBaseTokenAmount).add(_maxQuoteTokenAmount).div(2);
        require(actualAmount <= order.baseTokenAmount, "Too large amount");

        uint256 fee = actualAmount.mul(order.fee).div(10000);
        uint256 quoteTokenAmount = actualAmount.sub(fee);

        require(tote.transferFrom(order.makerAddress, address(this), quoteTokenAmount), "Transfer failed");
        require(weth.deposit.value(fee)(), "Deposit failed");
        require(weth.transfer(order.makerAddress, actualAmount), "Transfer failed");

        emit PerformBuy(order, actualAmount, fee);

        return actualAmount;
    }
    function validateOrder(
        address _makerAddress,
        address _baseTokenAddress,
        address _quoteTokenAddress,
        uint256 _baseTokenAmount,
        uint256 _quoteTokenAmount,
        uint256 _expiresAt,
        uint256 _nonce,
        uint256 _fee
    ) public view returns (bool) {
        bytes32 hash = keccak256(
            abi.encodePacked(
                "\x19Ethereum Signed Message:\n32",
                keccak256(
                    abi.encodePacked(
                        _makerAddress,
                        _baseTokenAddress,
                        _quoteTokenAddress,
                        _baseTokenAmount,
                        _quoteTokenAmount,
                        _expiresAt,
                        _nonce,
                        _fee
                    )
                )
            )
        );

        return (
            ecrecover(hash, _v, _r, _s) == _makerAddress &&
            _expiresAt > block.timestamp &&
            (_nonce == 0 || airSwap.nonces(_makerAddress) < _nonce)
        );
    }
    function withdrawETH(uint amount) public onlyOwner returns (bool) {
        owner.transfer(amount);
        return false;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function () public payable {}
    function approveToken(address _tokenAddress, uint256 _amount) public onlyOwner {
        TokenInterface _token = TokenInterface(_tokenAddress);
        require(_token.approve(this, _amount));
    }
}

