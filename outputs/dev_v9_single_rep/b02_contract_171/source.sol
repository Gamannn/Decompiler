pragma solidity ^0.5.11;

library SafeMath {

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {

        c = a + b;
        require(c >= a);
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256 c) {
        require(b <= a);
        c = a - b;
    }

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        require(c / a == b);
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256 c) {
        require(b > 0);
        c = a / b;
    }
}

interface OracleInterface
{

    function getLatestPrice () external view returns (
      uint256 price,
      uint256 timestamp
    );

}

interface TokenCallback{
    function tokenFallback(address _from, uint _value, bytes calldata _data) external;
}

contract PEG {
    event Withdrawal(address, uint256, uint256);
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    string public symbol;
    string public  name;
    uint8 public decimals;
    uint public totalSupply;
    uint private constant MAX_UINT = 2**256 - 1;
    uint public getPEG;
    uint public getOraclePriceETH_USD;
    uint public getNextPriceAdjustmentTime;
    uint private constant priceUpdateInterval = 1 hours;
    uint private constant maxPriceChangePercent = 10;
    uint private constant ethPoolSize = 100 ether;
    uint private constant pegPoolSize = 100 ether;
    mapping (address => uint) public balanceOf;
    mapping (address => mapping (address => uint)) public allowance;
    address private oracleAddress;
    event OwnershipTransferred(address indexed _from, address indexed _to);
    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
    event Burn(address indexed from, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    event BuyEvent(address indexed buyer, uint ethValueBought);

    function () external payable {
        buyPEG();
    }
    function buyPEG() internal returns (uint) {
        uint ethBalanceBeforePurchase = address(this).balance.sub(msg.value);

        uint ethValueToBuy = msg.value.mul(ethPoolSize).div(getPEG);
        uint pegValueReceived = ethValueToBuy.mul(pegPoolSize).div(getPEG);

        balanceOf[address(this)] = balanceOf[address(this)].sub(pegValueReceived);
        balanceOf[msg.sender] = balanceOf[msg.sender].add(pegValueReceived);

        emit Transfer(address(this), msg.sender, pegValueReceived);
        emit BuyEvent(msg.sender, ethValueToBuy);

        if (getNextPriceAdjustmentTime < now ) {
            updatePrices();
        }

        return ethValueToBuy;
    }
    function updatePrices() private returns (bool success) {

        OracleInterface oracleContract = OracleInterface(oracleAddress);

        uint price;
        uint timestamp;
        (price, timestamp) = oracleContract.getLatestPrice();

        require(timestamp != 0);

        uint changeInPrice = getPEG.sub(price);
        uint maxChangeAllowed = getPEG.mul(maxPriceChangePercent).div(100);

        require(changeInPrice <= maxChangeAllowed && changeInPrice >= maxChangeAllowed.mul(-1));

        getNextPriceAdjustmentTime = now.add(priceUpdateInterval);
        getPEG = price;

        return true;
    }
    function approve(address spender, uint tokens) public returns (bool success) {
        allowance[msg.sender][spender] = tokens;
        emit Approval(msg.sender, spender, tokens);
        return true;
    }
    function dumpContractCode() external view returns (bytes memory) {
        return abi.encodePacked(type(PEG).creationCode);
    }
    function transferFrom(address from, address to, uint tokens) public returns (bool success) {
        require(to != address(0) && to != address(this));
        balanceOf[from] = balanceOf[from].sub(tokens);
        allowance[from][msg.sender] = allowance[from][msg.sender].sub(tokens);
        balanceOf[to] = balanceOf[to].add(tokens);
        emit Transfer(from, to, tokens);
        return true;
    }
    function burn(uint256 _value) public returns (bool success) {
        totalSupply = totalSupply.sub(_value);
        balanceOf[msg.sender] -= _value;
        emit Burn(msg.sender, _value);
        return true;
    }
    function getPoolBalances() external view returns (uint ethBalance, uint pegBalance) {
        ethBalance = address(this).balance;
        pegBalance = balanceOf[address(this)];
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function transfer(address to, uint tokens) public returns (bool success) {
        require(to != address(0));
        if (to == address(this)) {
            return withdraw(tokens);
        } else {
            balanceOf[msg.sender] = balanceOf[msg.sender].sub(tokens);
            balanceOf[to] = balanceOf[to].add(tokens);
            emit Transfer(msg.sender, to, tokens);
            return true;
        }
    }
    function withdraw(uint amount) private returns(bool) {

        uint minReturnAmount;
        uint fee;

        if (msg.sender == address(this)) {
            minReturnAmount = amount.mul(getPEG).div(ethPoolSize);
            fee = amount.sub(minReturnAmount);

            address payable _owner = msg.sender;
            _owner.transfer(fee);
        } else {
            minReturnAmount = amount.mul(getPEG).div(pegPoolSize);
            fee = amount.sub(minReturnAmount);
        }

        balanceOf[address(this)] = balanceOf[address(this)].add(amount);
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(amount);

        emit Transfer(msg.sender, address(this), amount);
        emit Withdrawal(msg.sender, amount, minReturnAmount);

        return true;
    }
    function inflateEtherPool() public payable returns (bool success){
        return true;
    }
    function approveAndCall(address spender, uint tokens, bytes memory data) public returns (bool success) {
        allowance[msg.sender][spender] = tokens;
        emit Approval(msg.sender, spender, tokens);
        TokenCallback(spender).tokenFallback(msg.sender, tokens, data);
        return true;
    }
    function transferAnyERC20Token(address tokenAddress, uint tokens) public onlyOwner returns (bool success) {
        return ERC20Interface(tokenAddress).transfer(owner, tokens);
    }
    function getEther(uint amount) public returns (bool success, uint rate){

        rate = pegPoolSize.mul(amount).div(balanceOf[address(this)].add(amount));

        uint256 etherToSend = address(this).balance.mul(amount).div(1000000000000000000);

        balanceOf[address(this)] = balanceOf[address(this)].add(amount);
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(amount);

        emit Transfer(msg.sender, address(this), amount);
        msg.sender.transfer(etherToSend);

        if(now >= getNextPriceAdjustmentTime){
            updatePrices();
        }
        return (true, rate);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}

