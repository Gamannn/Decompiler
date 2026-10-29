pragma solidity ^0.5.16;

contract DGD {
    function balanceOf(address _owner) external returns (uint256);
    function transfer(address _to, uint256 _value) external returns (bool);
}

contract Burner {
    uint256 public weiPerNanoDGD;
    bool public isInitialized;
    address private _owner;
    DGD public dgdTokenContract;
    event Initialized();
    modifier onlyOwner() {
        require(msg.sender == _owner);
        _;
    }

    function owner() public view returns (address) {
        return _owner;
    }
    function init(uint256 _weiPerNanoDGD, address _dgdTokenContractAddress) public onlyOwner returns (bool success) {
        require(!isInitialized, "contract is already initialized");
        require(_weiPerNanoDGD > 0, "rate cannot be zero");
        require(_dgdTokenContractAddress != address(0), "token contract address cannot be empty");

        weiPerNanoDGD = _weiPerNanoDGD;
        dgdTokenContract = DGD(_dgdTokenContractAddress);

        isInitialized = true;
        return true;
    }
    function () external payable {}
    function burn() public returns(bool success){
        require(isInitialized, "contract is not initialized");
        uint256 nanoDGBalance = dgdTokenContract.balanceOf(msg.sender);

        uint256 weiAmount = mul(nanoDGBalance, weiPerNanoDGD);
        require(address(this).balance >= weiAmount, "#Tranfer from Ether failed");

        if(!dgdTokenContract.transfer(address(0), nanoDGBalance)) revert("%Transfer from DGD token failed");
        msg.sender.transfer(weiAmount);
        emit Transfer(msg.sender, nanoDGBalance);
        return true;
    }
    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }
}

