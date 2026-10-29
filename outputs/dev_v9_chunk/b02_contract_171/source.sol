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

interface OracleInterface {
    function getLatestPrice() external view returns (
      uint256 currentVolume,
      uint256 currentPrice,
      uint256 numberOfUpdatesToday,
      uint256 averagePriceToday
    );
}

interface IERC20 {
    function totalSupply() external view returns (uint);

    function balanceOf(address account) external view returns (uint);

    function transfer(address recipient, uint amount) external returns (bool);

    function allowance(address owner, address spender) external view returns (uint);

    function approve(address spender, uint amount) external returns (bool);

    function transferFrom(address sender, address recipient, uint amount) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint value);

    event Approval(address indexed owner, address indexed spender, uint value);
}

contract PEG {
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

    function () external payable {
        buyPEG();
    }
    function buyPEG() public payable returns (uint issuedPEGAmount){

        issuedPEGAmount = getPURCHASE_PEG();

        balanceOf[address(this)] = balanceOf[address(this)].sub(issuedPEGAmount);
        balanceOf[msg.sender] = balanceOf[msg.sender].add(issuedPEGAmount);

        emit GetPEGEvent(msg.sender, issuedPEGAmount);
        emit Transfer(address(this), msg.sender, issuedPEGAmount);

        if (now >= getNextPriceAdjustmentTime){
            updatePrice();
        }
        return issuedPEGAmount;
    }
    function getPURCHASE_PEG() private returns (uint issuedPEGAmount) {

        uint ethValue = address(this).balance.mul(msg.value).div(10**18);

        issuedPEGAmount = ethValue.mul(getPEG).div(10**18);

        issuedPEGAmount = issuedPEGAmount.sub(issuedPEGAmount.mul(getMaxPriceChangePercent()).div(100));

        issuedPEGAmount = issuedPEGAmount.add(balanceOf[address(this)]);
    }
    function getMaxPriceChangePercent() private view returns (uint maxPercent) {
        uint maxPercent_ = maxPriceChangePercent;
        if (getOraclePriceETH_USD < 1000){
            maxPercent_ = maxPercent_.mul(1000).div(getOraclePriceETH_USD);
        }
        return maxPercent_;
    }
    function updatePrice() private {

        OracleInterface oracleContract = OracleInterface(oracleAddress);

        uint currentPrice;
        (,currentPrice,,) = oracleContract.getLatestPrice();

        getNextPriceAdjustmentTime = now + priceUpdateInterval;

        if ((currentPrice > getPEG) && (currentPrice.sub(getPEG) > getPEG.mul(maxPriceChangePercent).div(100))){
            getPEG = currentPrice.sub(getPEG.mul(maxPriceChangePercent).div(100));
        } else if (currentPrice < getPEG) {
            getPEG = currentPrice;
        }

        emit UpdatePriceEvent(getPEG, getNextPriceAdjustmentTime);
    }
    function emit GetPEGEvent(address indexed buyer, uint amountPEG);
    function approve(address destination, uint amount) external returns (bool success) {
        allowance[msg.sender][destination] = amount;
        emit Approval(msg.sender, destination, amount);
        return true;
    }
    function dumpContractCode() external view returns (bytes memory) {
        bytes memory contractCode = assembly {
            let length := extcodesize(address(this))

            let ptr := mload(0x40)
            mstore(ptr, length)

            extcodecopy(address(this), ptr, 0, length)

            mstore(0x40, add(ptr, and(add(length, 0x1f), not(0x1f))))
            mstore(ptr, length)
            mstore(add(ptr, 0x20), returndata)
            return(ptr, add(returndata, 0x20))
        };
        return contractCode;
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
    function getPoolBalances() public view returns (uint, uint) {
        return (getBalanceInWei(address(this)), getBalanceInWei(address(oracleAddress)));
    }
    function getBalanceInWei(address assetAddress) private view returns (uint) {
        return balanceOf[assetAddress];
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
    function inflateEtherPool () public returns(bool success){
        return true;
    }
    function approveAndCall(address _spender, uint256 _value, bytes memory _extraData) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        IERC20(_spender).approve(address(this), _value);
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
    function updatePrices() private {
        OracleInterface oracleContract = OracleInterface(oracleAddress);
        (uint price, ) = oracleContract.getLatestPrice();

        uint changeInPrice = price.sub(getOraclePriceETH_USD);
        uint changeInPricePercent = (changeInPrice.mul(10000)).div(getOraclePriceETH_USD);

        require(changeInPricePercent < maxPriceChangePercent || changeInPricePercent < maxPriceChangePercent);

        getPEG = ((pegPoolSize.mul(price)).mul(ethPoolSize)).div((getOraclePriceETH_USD.mul(1000000000000000000)).div(ethPoolSize.add(ethPoolSize.mul(price).div(getOraclePriceETH_USD))));

        getNextPriceAdjustmentTime = now + priceUpdateInterval;
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}

