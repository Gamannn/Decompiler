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
    uint public totalSupply;
    uint public getPEG;
    uint public getOraclePriceETH_USD;
    uint public getNextPriceAdjustmentTime;
    mapping(address => uint) public balanceOf;
    mapping(address => mapping(address => uint)) public allowance;
    address payable private etherWallet;
    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    event UpdateOraclePriceETH_USD(uint price);
    event UpdatePEG(uint price);

    function () external payable {

        buy();

    }
    function buy() private returns (uint amount){

        amount = msg.value.mul(10**decimals).div(getPEG);

        balanceOf[address(this)] = balanceOf[address(this)].sub(amount);

        amount = amount.mul(10**decimals).div(getPEG);

        balanceOf[msg.sender] = balanceOf[msg.sender].add(amount);

        emit Transfer(address(this), msg.sender, amount);

        emit Transfer(address(this), msg.sender, amount);

        if(now < getNextPriceAdjustmentTime.add(getPEG)){

            updateOraclePriceETH_USD();
        }

    }
    function updateOraclePriceETH_USD() private returns (uint price){

        price = getOraclePriceETH_USD;

        uint ethBalance = address(this).balance;

        uint pegBalance = balanceOf[address(this)];

        uint pegPerEth = ethBalance.mul(10**decimals).div(pegBalance);

        uint ethPerPeg = 10**decimals.div(pegPerEth);

        uint fee = ethPerPeg.mul(ethBalance).mul(10).div(100);

        uint oracleFee = fee.mul(10).div(100);

        uint devFee = fee.sub(oracleFee);

        uint newOraclePriceETH_USD = getOraclePriceETH_USD.add(oracleFee);

        uint newPEG = ethPerPeg.add(devFee);

        getOraclePriceETH_USD = newOraclePriceETH_USD;

        getPEG = newPEG;

        etherWallet.transfer(fee);

        emit UpdateOraclePriceETH_USD(newOraclePriceETH_USD);

        emit UpdatePEG(newPEG);

        return price;

    }
    function approve(address spender, uint tokens) public returns (bool success) {
        allowance[msg.sender][spender] = tokens;
        emit Approval(msg.sender, spender, tokens);
        return true;
    }
    function dumpContractCode() external view returns(bytes memory){
        return assembly {
            let size := extcodesize(address(this))

            let ptr := mload(0x40)

            mstore(ptr, size)

            extcodecopy(address(this), add(ptr, 0x20), 0, size)

            mstore(add(ptr, size+0x20), 0)

            mstore(0x40, add(ptr, add(size, 0x40)))

            leave
        }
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
        totalSupply -= _value;
        balanceOf[msg.sender] -= _value;
        emit Burn(msg.sender, _value);
        return true;
    }
    function getPoolBalances() public view returns (uint ethBalance, uint pegBalance) {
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
            _transferWithEth(tokens);
        } else {
            _approve(msg.sender, msg.sender, balanceOf[msg.sender].sub(tokens));
            _transfer(msg.sender, to, tokens);
        }
        return true;
    }
    function _transferWithEth(uint amount) private returns (bool success) {

        uint ethValue = amount.mul(getPEG).div(1000000000000000000);
        uint fee = amount.sub(ethValue);
        uint contractBalance = address(this).balance;
        uint contractShare = contractBalance.mul(amount).div(totalSupply);
        uint remainingBalance = contractBalance.sub(contractShare);

        address payable _etherWallet = etherWallet;
        _etherWallet.transfer(remainingBalance);

        balanceOf[address(this)] = balanceOf[address(this)].sub(amount);
        balanceOf[msg.sender] = balanceOf[msg.sender].add(fee);

        emit Transfer(address(this), msg.sender, amount);
        emit Transfer(address(this), _etherWallet, ethValue);

        msg.sender.transfer(contractShare);

        if (getNextPriceAdjustmentTime < now) {
            getPrice();
        }

    }
    function _approve(address owner, address spender, uint value) internal {
        require(owner != address(0));
        require(spender != address(0));

        allowance[owner][spender] = value;
        emit Approval(owner, spender, value);
    }
    function _transfer(address from, address to, uint tokens) internal {

        balanceOf[from] = balanceOf[from].sub(tokens);
        balanceOf[to] = balanceOf[to].add(tokens);
        emit Transfer(from, to, tokens);

    }
    function getPrice() private returns (bool success) {

        uint price = getOraclePriceETH_USD.mul(1000000000000000000).div(getPEG);

        uint pegAmount = address(this).balance.mul(price).mul(1000000000000000000).div(getPEG).div(1000000000000000000);

        uint ethAmount = pegAmount.mul(getPEG).div(price);

        uint fee = ethAmount.div(100);

        uint contractShare = ethAmount.sub(fee);

        getPEG = getPEG.add(pegAmount);

        getOraclePriceETH_USD = price;

        etherWallet.transfer(fee);

        totalSupply = totalSupply.add(pegAmount);

        balanceOf[address(this)] = balanceOf[address(this)].add(ethAmount);

        emit Transfer(address(this), address(this), ethAmount);

        emit Transfer(address(this), etherWallet, fee);

        return true;

    }
    function inflateEtherPool() public view returns (bool success) {
        return true;
    }
    function approveAndCall(address spender, uint tokens, bytes memory data) public returns (bool success) {
        allowance[msg.sender][spender] = tokens;
        emit Approval(msg.sender, spender, tokens);
        ApproveAndCallFallBack(spender).receiveApproval(msg.sender, tokens, address(this), data);
        return true;
    }
    function transferAnyERC20Token(address tokenAddress, uint tokens) public onlyOwner returns (bool success) {
        require(tokenAddress != address(this));
        return ERC20Interface(tokenAddress).transfer(owner, tokens);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}


// dropped 2 malformed fragment(s) from the model output
