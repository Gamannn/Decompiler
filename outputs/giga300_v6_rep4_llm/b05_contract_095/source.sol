pragma solidity ^0.4.18;

library SafeMath {

  function mul(uint256 a, uint256 b) internal pure returns (uint256) {
    if (a == 0) {
      return 0;
    }
    uint256 c = a * b;
    assert(c / a == b);
    return c;
  }

  function div(uint256 a, uint256 b) internal pure returns (uint256) {

    uint256 c = a / b;

    return c;
  }

  function sub(uint256 a, uint256 b) internal pure returns (uint256) {
    assert(b <= a);
    return a - b;
  }

  function add(uint256 a, uint256 b) internal pure returns (uint256) {
    uint256 c = a + b;
    assert(c >= a);
    return c;
  }
}

contract ScamMarket {
    address public owner;
    uint[] public allScamsForSale;
    mapping(uint => uint) public startingPriceOf;
    mapping(uint => uint) public priceOf;
    mapping(uint => address) public getOwner;
    mapping(uint => string) public getScam;
    uint cut = 10;
    event LogListedScam(
        uint indexed scamId,
        address indexed seller,
        uint price
    );
    event LogBoughtScam(
        uint indexed scamId,
        address indexed buyer,
        uint price
    );
    modifier onlyOwner {
      require(msg.sender == owner);
      _;
    }

    function listScam(uint scamId, string scamName, uint price) public onlyOwner {

        require(price > 0);

        require(startingPriceOf[scamId] == 0);

        require(getOwner[scamId] == 0x0);

        getOwner[scamId] = msg.sender;

        startingPriceOf[scamId] = price;

        priceOf[scamId] = price;

        getScam[scamId] = scamName;

        allScamsForSale.push(scamId);
    }
    function withdraw() public onlyOwner {
        owner.transfer(this.balance);
    }
    function nextPriceOf(uint _scamId) public view returns (uint) {
        return calculateNextPrice(priceOf[_scamId]);
    }
    function setCut(uint _cut) public onlyOwner {
        require(_cut >= 0 && _cut <= 10);
        cut = _cut;
    }
    function buy(uint scamId) external payable {
        require(address(msg.sender).code.length == 0);

        require(priceOf[scamId] > 0);

        address currentOwner = getOwner[scamId];
        require(currentOwner != address(0));

        require(msg.value == priceOf[scamId]);

        address newBuyer = msg.sender;

        require(newBuyer != currentOwner);

        address previousOwner = currentOwner;

        getOwner[scamId] = newBuyer;

        priceOf[scamId] = nextPriceOf(scamId);

        LogBoughtScam(scamId, newBuyer, priceOf[scamId]);
        LogBoughtScam(scamId, previousOwner, priceOf[scamId]);

        uint fee = SafeMath.div(SafeMath.mul(priceOf[scamId],cut),100);

        uint amountToSendToPreviousOwner = priceOf[scamId]-fee;

        previousOwner.transfer(amountToSendToPreviousOwner);

    }
    function calculateNextPrice(uint _scamId) public view returns (uint) {
        return SafeMath.div(SafeMath.mul(priceOf[_scamId], 100 + cut), 100);
    }
    function setOwner(address newOwner) public onlyOwner {
        owner = newOwner;
    }
    function getNumberOfScams()
    public
    view
    returns (uint)
    {
        return allScamsForSale.length;
    }
}

