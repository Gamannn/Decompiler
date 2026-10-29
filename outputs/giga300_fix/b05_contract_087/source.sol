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

contract ERC20Basic {
  function totalSupply() public view returns (uint256);
  function balanceOf(address who) public view returns (uint256);
  function transfer(address to, uint256 value) public returns (bool);
  event Transfer(address indexed from, address indexed to, uint256 value);
}

contract TotleProxy {
    using SafeMath for uint256;
    address public owner;
    Airswap airSwap;
    WETH weth;
    Totle totle;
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
        totle = Totle(_totle);
    }
    function airSwap() public view returns (Airswap) {
        return airSwap;
    }
    function weth() public view returns(WETH) {
        return weth;
    }
    function getAvailableAmount(
      address[8] _addresses,
      uint256[6] _values,
      uint256 _minPrice,
      uint8 _v,
      bytes32 _r,
      bytes32 _s
    ) public view returns (uint256 availableAmount) {
      return _values[5];
    }
    function performSell(
        address[8] _addresses,
        uint256[6] _values,
        uint256 _minEthReceived,
        uint256 _maxGasPrice,
        uint8 _v,
        bytes32 _r,
        bytes32 _s
    ) public payable returns (bool success) {
        address maker = _addresses[0];
        address taker = msg.sender;
        address tokenMaker = _addresses[1];
        address tokenTaker = _addresses[2];
        uint256 amountMaker = _values[0];
        uint256 amountTaker = _values[1];

        require(validateOrder(maker, amountMaker, tokenMaker, tokenTaker, amountTaker, address(totele), 0, 0));

        Totle.Order memory order = Totle.Order({
            maker: maker,
            nonce: 0,
            expiry: 0,
            tokenGet: tokenTaker,
            amountGet: amountTaker,
            tokenGive: tokenMaker,
            amountGive: amountMaker
        });

        Totle.Totals memory totals = Totle.Totals(0, 0);

        Totle.SignedTotals signedTotals = Totle.SignedTotals(totals, 0);

        Totle.Signature memory signature = Totle.Signature(_v, _r, _s);

        Totle.Totals memory result = totle.matchOrders(order, signedTotals, signature);

        require(result.totalsGiven == amountMaker);

        weth.deposit.value(amountMaker)();
        weth.transferFrom(taker, address(weth), amountMaker);
        weth.approve(address(airSwap), amountMaker);
        airSwap.swap(
            order,
            signedTotals,
            signature,
            address(weth),
            _maxGasPrice
        );

        require(weth.balanceOf(address(this)) >= _minEthReceived);

        weth.withdraw(weth.balanceOf(address(this)));
        taker.transfer(weth.balanceOf(address(this)));

        return true;
    }
    function withdrawToken(address tokenAddress, uint256 amount) external onlyOwner returns(bool){
      return ERC20Basic(tokenAddress).transfer(owner,amount);
    }
    function totle() public view returns (Totle) {
        return totle;
    }
    function performBuy(
        address[8] _addresses,
        uint256[6] _values,
        uint256 _minEthReceived,
        uint256 _maxTokensToBurn,
        uint8 _v,
        bytes32 _r,
        bytes32 _s
    ) public payable returns (bool success) {
        address maker = _addresses[0];
        address taker = msg.sender;
        address tokenMaker = _addresses[1];
        address tokenTaker = _addresses[2];
        uint256 amountMaker = _values[0];
        uint256 amountTaker = _values[1];

        require(validateOrder(maker, amountMaker, tokenMaker, tokenTaker, amountTaker, address(airSwap), address(weth), address(totele)));

        uint256 ethReceived = 0;

        if (tokenMaker != address(weth)) {
            require(tokenMaker.call(bytes4(keccak256("approve(address,uint256)")), address(airSwap), amountMaker));
            (success, ) = address(airSwap).call.value(_values[2])(bytes4(keccak256("buy((address,uint256,address,address,uint256),(address,uint256),uint8,bytes32,bytes32)")),
                (maker, amountMaker, tokenMaker, tokenTaker, amountTaker),
                (taker, amountTaker),
                _v,
                _r,
                _s
            );

            ethReceived = address(this).balance.sub(_values[2]);
        } else {
            require(weth.deposit.value(amountTaker)());
            require(tokenMaker.call(bytes4(keccak256("approve(address,uint256)")), address(airSwap), amountMaker));

            (success, ) = address(airSwap).call(bytes4(keccak256("buy((address,uint256,address,address,uint256),(address,uint256),uint8,bytes32,bytes32)")),
                (maker, amountMaker, tokenMaker, tokenTaker, amountTaker),
                (taker, amountTaker),
                _v,
                _r,
                _s
            );

            ethReceived = address(this).balance.sub(_values[2]);

            require(weth.withdraw(ethReceived));
        }

        require(ethReceived >= _minEthReceived);

        if (amountTaker < _maxTokensToBurn) {
            require(totele.burnTokens(tokenTaker, _maxTokensToBurn.sub(amountTaker)));
        }

        return true;
    }
    function validateOrder(
        address makerToken,
        uint256 makerTokenAmount,
        address takerToken,
        address maker,
        uint256 nonce,
        address taker,
        uint256 expiry,
        uint256 salt
    ) public view returns(bool) {
        return airSwap.validateOrder(
            makerToken,
            makerTokenAmount,
            takerToken,
            maker,
            nonce,
            taker,
            expiry,
            salt
        );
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
        require(tokenAddress.call(bytes4(keccak256("approve(address,uint256)")), airSwap, amount));
    }
}

