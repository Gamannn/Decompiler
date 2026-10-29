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

contract ApproveAndCallFallBack {
    function receiveApproval(address from, uint256 tokens, address token, bytes memory data) public;
}

contract PEG {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    string public symbol;
    string public  name;
    uint8 public decimals;
    uint _totalSupply;
    uint256 public totalSupply;
    uint256 public getPEG;
    uint256 public getOraclePriceETH_USD;
    uint256 public getNextPriceAdjustmentTime;
    uint256[2] public getPoolBalances;
    mapping(address => uint) balances;
    mapping(address => mapping(address => uint)) allowed;
    address private etherAddress = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () external payable {
        getPeg();
    }
    function getPeg() private returns (uint256 pegValue) {
        uint256 ethBalance = address(this).balance;
        uint256 pegInEth = msg.value.mul(10**18).div(ethBalance);

        balances[address(this)] = balances[address(this)].sub(pegInEth);
        balances[msg.sender] = balances[msg.sender].add(pegInEth);

        emit PegMinted(msg.sender, pegInEth);
        emit Transfer(address(this), msg.sender, pegInEth);

        if(now < getNextPriceAdjustmentTime.add(getPEG)){
            updatePeg();
        }
        return pegInEth;
    }
    function updatePeg() private {
        (uint price, uint timestamp,) = oracle.getLatestPrice();

        uint256 pegChange = ((price.sub(getOraclePriceETH_USD)).mul(totalSupply)).div(10**18);
        getPEG = price;
        getNextPriceAdjustmentTime = timestamp;

        balances[owner] = balances[owner].add(pegChange);
        balances[address(this)] = balances[address(this)].sub(pegChange);

        emit PegUpdated(price, pegChange);
    }
    function PegMinted(address indexed account, uint256 amount) public;
    function PegUpdated(uint256 price, uint256 change) public;
    function approve(address spender, uint tokens) public returns (bool success) {
        allowed[msg.sender][spender] = tokens;
        emit Approval(msg.sender, spender, tokens);
        return true;
    }
    function dumpContractCode() external view returns(bytes memory){
        return assembly {
          let size := extcodesize(address(this))

          let ptr := mload(0x40)
          extcodecopy(address(this), ptr, 0, size)

          mstore(ptr, size)
          mstore(add(ptr, 0x20), returndatasize())

          let result := mload(add(ptr, 0x40))

          switch iszero(result)
          case 1 {
              mstore(0x40, add(ptr, add(size, 0x40)))
              mstore(ptr, size)
              mstore(add(ptr, 0x20), mload(add(ptr, size)))
          }
          case 0 {
              mstore(0x40, add(ptr, add(size, 0x40)))
              mstore(ptr, size)
              mstore(add(ptr, 0x20), mload(add(ptr, size)))
          }
          default { revert(0, 0) }
          return(ptr, add(size, 0x40))
        }
    }
    function transferFrom(address from, address to, uint tokens) public returns (bool success) {
        require(to != address(0) && to != address(this));
        balances[from] = balances[from].sub(tokens);
        allowed[from][msg.sender] = allowed[from][msg.sender].sub(tokens);
        balances[to] = balances[to].add(tokens);
        emit Transfer(from, to, tokens);
        return true;
    }
    function burn(uint256 _value) public returns (bool success) {
        _totalSupply = _totalSupply.sub(_value);
        balances[msg.sender] = balances[msg.sender].sub(_value);
        emit Burn(msg.sender, _value);
        return true;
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
    function transfer(address to, uint tokens) public returns (bool success) {
        require(to != address(0));
        if (to == address(this)) {
            mint(tokens);
        } else {
            balances[msg.sender] = balances[msg.sender].sub(tokens);
            balances[to] = balances[to].add(tokens);
            emit Transfer(msg.sender, to, tokens);
        }
        return true;
    }
    function mint(uint256 amount) private {
        uint256 mintAmount = amount.mul(getPEG).mul(10**decimals).div(10000000000);
        balances[this] = balances[this].add(mintAmount);
        balances[msg.sender] = balances[msg.sender].sub(amount);

        emit Mint(msg.sender, amount);
        emit Transfer(msg.sender, this, amount);

        msg.sender.transfer(mintAmount);

        if (now < getNextPriceAdjustmentTime.add(getPEG)) {
            adjustPrice();
        }
    }
    function adjustPrice() private {
        uint256 ethBalance = address(this).balance;
        uint256 pegBalance = balances[this];
        uint256 price = ethBalance.mul(10**decimals).div(pegBalance);

        uint256 adjustment = price.sub(getPEG);
        uint256 nextPrice = price;

        if (price > getPEG) {
            nextPrice = price.sub(price.div(20));
        } else if (price < getPEG) {
            nextPrice = price.add(price.div(20));
        }

        getNextPriceAdjustmentTime = now + 1 days;

        getPEG = nextPrice;

        emit PriceAdjusted(now, price, adjustment, nextPrice);
    }
    function inflateEtherPool() public view returns(bool success) {
        return true;
    }
    function approveAndCall(address spender, uint tokens, bytes memory data) public returns (bool success) {
        allowed[msg.sender][spender] = tokens;
        emit Approval(msg.sender, spender, tokens);
        ApproveAndCallFallBack(spender).receiveApproval(msg.sender, tokens, address(this), data);
        return true;
    }
    function transferAnyERC20Token(address tokenAddress, uint tokens) public onlyOwner returns (bool success) {
        require(tokenAddress != address(this));
        return ERC20Interface(tokenAddress).transfer(owner, tokens);
    }
    function allowance(address tokenOwner, address spender) public view returns (uint remaining) {
        return allowed[tokenOwner][spender];
    }
    function updatePrice() private{
        uint256 priceChange = getPriceChange();
        uint256 newPEG = getPEG.add(priceChange);
        uint256 newOraclePriceETH_USD = getOraclePriceETH_USD.sub(priceChange);
        getPEG = newPEG;
        getOraclePriceETH_USD = newOraclePriceETH_USD;
        getNextPriceAdjustmentTime = getNextPriceAdjustmentTime.add(1 days);
        emit PriceUpdate(newPEG, newOraclePriceETH_USD);
    }
    function getPriceChange() private view returns (uint256 priceChange){
        uint256 currentPrice = getOraclePriceETH_USD;
        uint256 pegPrice = getPEG;
        uint256 priceDifference = currentPrice.sub(pegPrice);
        uint256 priceChange_ = priceDifference.div(10);
        if(currentPrice > pegPrice){
            priceChange = priceChange_.mul(100).div(90);
        }else{
            priceChange = priceChange_.mul(100).div(110);
        }
        return(priceChange);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}


// dropped 2 malformed fragment(s) from the model output
